---
name: desearch-x-search
description: Search X (Twitter) in real time. Find posts by keyword, user, or hashtag. Get a user's timeline, replies, retweeters, or fetch specific posts by ID or URL. Supports advanced filters like date range, language, engagement thresholds, and media type.
metadata: {"clawdbot":{"emoji":"𝕏","homepage":"https://desearch.ai","requires":{"env":["DESEARCH_API_KEY"]}}}
---

# X (Twitter) Search By Desearch

Real-time X/Twitter search and monitoring. Search posts, track users, get timelines, replies, and retweeters with powerful filtering.

## Setup

1. Get an API key from https://console.desearch.ai
2. Set environment variable: `export DESEARCH_API_KEY='your-key-here'`

## Common Fields

All tweet-returning endpoints share these shapes. Fields marked `*` are always present.

### Tweet
| Field | Type | Description |
|-------|------|-------------|
| `id`* | string | Post ID |
| `text`* | string | Post content |
| `created_at`* | string | ISO 8601 timestamp |
| `url` | string\|null | Direct link: `https://x.com/{username}/status/{id}` |
| `like_count`* | int | Likes |
| `retweet_count`* | int | Retweets |
| `reply_count`* | int | Replies |
| `quote_count`* | int | Quotes |
| `bookmark_count`* | int | Bookmarks |
| `view_count` | int\|null | Views |
| `lang` | string\|null | Language code (e.g. `en`) |
| `is_retweet` | bool\|null | Is a retweet |
| `is_quote_tweet` | bool\|null | Is a quote tweet |
| `conversation_id` | string\|null | Thread ID |
| `in_reply_to_screen_name` | string\|null | Username of post being replied to |
| `in_reply_to_status_id` | string\|null | ID of post being replied to |
| `media` | array\|null | `[{media_url, type}]` — type: `photo`, `video`, `animated_gif` |
| `entities` | object\|null | `{hashtags, symbols, urls, user_mentions}` |
| `quote` | Tweet\|null | Nested quoted tweet |
| `retweet` | Tweet\|null | Original tweet _(timeline endpoint only)_ |
| `user` | User\|null | Post author — see User below |

### User
| Field | Type | Description |
|-------|------|-------------|
| `id`* | string | User ID |
| `username`* | string | @handle (without `@`) |
| `name` | string\|null | Display name |
| `url` | string\|null | Profile URL |
| `description` | string\|null | Bio |
| `followers_count` | int\|null | Followers |
| `followings_count` | int\|null | Following |
| `statuses_count` | int\|null | Total tweets posted |
| `verified` | bool\|null | Legacy verified badge |
| `is_blue_verified` | bool\|null | Twitter Blue subscriber |
| `location` | string\|null | Self-reported location |
| `created_at` | string\|null | Account creation date |
| `profile_image_url` | string\|null | Avatar URL |

## Endpoints

### `x` — Search Posts

Search X posts by keyword, hashtag, or user with engagement filters.

```bash
scripts/desearch.py x "Bittensor TAO" --sort Latest --count 10
scripts/desearch.py x "AI news" --user elonmusk --start-date 2025-01-01
scripts/desearch.py x "crypto" --min-likes 100 --verified --lang en
```

**Options:**
| Option | Description |
|--------|-------------|
| `--sort` | `Top` (default) or `Latest` |
| `--user`, `-u` | Filter to posts by username |
| `--start-date` | Start date UTC (YYYY-MM-DD) |
| `--end-date` | End date UTC (YYYY-MM-DD) |
| `--lang` | Language code (e.g. `en`, `es`) |
| `--verified` | Only verified users |
| `--blue-verified` | Only Twitter Blue users |
| `--is-quote` | Only quote tweets |
| `--is-video` | Only posts with video |
| `--is-image` | Only posts with images |
| `--min-retweets` | Minimum retweet count |
| `--min-replies` | Minimum reply count |
| `--min-likes` | Minimum like count |
| `--count`, `-n` | Results count (default: 20, max: 100) |

**Response:** `Tweet[]`


### `x_post` — Retrieve Post by ID

Fetch a single post by its numeric ID.

```bash
scripts/desearch.py x_post 1892527552029499853
```

**Response:** `Tweet`


### `x_urls` — Fetch Posts by URLs

Retrieve one or more posts by their X URLs.

```bash
scripts/desearch.py x_urls "https://x.com/user/status/123" "https://x.com/user/status/456"
```

**Response:** `Tweet[]`


### `x_user` — Search Posts by User

Search within a specific user's posts for a keyword.

```bash
scripts/desearch.py x_user elonmusk --query "AI" --count 10
```

**Options:**
| Option | Description |
|--------|-------------|
| `--query`, `-q` | Keyword to filter the user's posts |
| `--count`, `-n` | Results count (default: 10, max: 100) |

**Response:** `Tweet[]`


### `x_timeline` — Get User Timeline

Fetch the most recent posts from a user's timeline. Retweets include a `retweet` field with the original post.

```bash
scripts/desearch.py x_timeline elonmusk --count 20
```

**Options:**
| Option | Description |
|--------|-------------|
| `--count`, `-n` | Number of posts (default: 20, max: 100) |

**Response:** `{ user: User, tweets: Tweet[] }`


### `x_retweeters` — Get Retweeters of a Post

List users who retweeted a specific post. Supports cursor-based pagination.

```bash
scripts/desearch.py x_retweeters 1982770537081532854
scripts/desearch.py x_retweeters 1982770537081532854 --cursor "AAAAANextCursorValue=="
```

**Options:**
| Option | Description |
|--------|-------------|
| `--cursor` | Pagination cursor from a previous response |

**Response:** `{ users: User[], next_cursor: string|null }` — `next_cursor` is `null` when no more pages remain.


### `x_replies` — Get User's Replies

Fetch a user's tweets-and-replies timeline. Replies have `in_reply_to_screen_name` and `in_reply_to_status_id` set.

```bash
scripts/desearch.py x_replies elonmusk --count 10
scripts/desearch.py x_replies elonmusk --query "AI" --count 10
```

**Options:**
| Option | Description |
|--------|-------------|
| `--count`, `-n` | Results count (default: 10, max: 100) |
| `--query`, `-q` | Filter keyword |

**Response:** `Tweet[]`


### `x_post_replies` — Get Replies to a Post

Fetch replies to a specific post by ID.

```bash
scripts/desearch.py x_post_replies 1234567890 --count 10
scripts/desearch.py x_post_replies 1234567890 --query "thanks" --count 5
```

**Options:**
| Option | Description |
|--------|-------------|
| `--count`, `-n` | Results count (default: 10, max: 100) |
| `--query`, `-q` | Filter keyword within replies |

**Response:** `Tweet[]`

### Errors
Status 401, Unauthorized (e.g., missing/invalid API key)
```json
{
  "detail": "Invalid or missing API key"
}
```

Status 402, Payment Required (e.g., balance depleted)
```json
{
  "detail": "Insufficient balance, please add funds to your account to continue using the service."
}
```

## Resources
- [API Reference](https://desearch.ai/docs/api-reference)
- [Desearch Console](https://console.desearch.ai)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "okradze",
  "slug": "desearch-x-search",
  "displayName": "X (Twitter) Search by Desearch",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771925146000,
    "commit": "https://github.com/openclaw/skills/commit/f517a1e5894ae7193ddb5813429b287aec074981"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771407952826,
      "commit": "https://github.com/openclaw/skills/commit/f728d5afdc1fe4648add7b5d95755fea163be087"
    }
  ]
}
```

### scripts/desearch.py

```python
#!/usr/bin/env python3
"""
Desearch X (Twitter) Search CLI - Real-time X/Twitter search and monitoring.

Usage:
    desearch <command> <query> [options]

Commands:
    x, x_post, x_urls, x_user, x_timeline,
    x_retweeters, x_replies, x_post_replies

Environment:
    DESEARCH_API_KEY - Required API key from desearch.ai
"""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

DESEARCH_BASE = "https://api.desearch.ai"

COMMANDS = [
    "x",
    "x_post",
    "x_urls",
    "x_user",
    "x_timeline",
    "x_retweeters",
    "x_replies",
    "x_post_replies",
]


def get_api_key() -> str:
    key = os.environ.get("DESEARCH_API_KEY")
    if not key:
        print("Error: DESEARCH_API_KEY environment variable not set", file=sys.stderr)
        print("Get your key at https://console.desearch.ai", file=sys.stderr)
        sys.exit(1)
    return key


def api_request(
    method: str, path: str, params: dict = None, body: dict = None
) -> dict | str:
    api_key = get_api_key()
    url = f"{DESEARCH_BASE}{path}"

    if method == "GET" and params:
        filtered = {k: v for k, v in params.items() if v is not None}
        if filtered:
            url = f"{url}?{urlencode(filtered, doseq=True)}"

    headers = {
        "Authorization": f"{api_key}",
        "Content-Type": "application/json",
        "User-Agent": "Desearch-Clawdbot/1.0",
    }

    data = None
    if method == "POST" and body:
        data = json.dumps(body).encode()

    try:
        req = Request(url, data=data, headers=headers, method=method)
        with urlopen(req, timeout=60) as response:
            raw = response.read().decode()
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return raw
    except HTTPError as e:
        error_body = e.read().decode() if e.fp else ""
        try:
            return json.loads(error_body)
        except (json.JSONDecodeError, Exception):
            return {"error": f"HTTP {e.code}: {e.reason}", "details": error_body}
    except URLError as e:
        return {"error": f"Connection failed: {e.reason}"}
    except Exception as e:
        return {"error": str(e)}


def cmd_x(args):
    params = {
        "query": args.query,
        "sort": args.sort,
        "user": args.user,
        "start_date": args.start_date,
        "end_date": args.end_date,
        "lang": args.lang,
        "count": args.count,
    }
    if args.verified:
        params["verified"] = "true"
    if args.blue_verified:
        params["blue_verified"] = "true"
    if args.is_quote:
        params["is_quote"] = "true"
    if args.is_video:
        params["is_video"] = "true"
    if args.is_image:
        params["is_image"] = "true"
    if args.min_retweets is not None:
        params["min_retweets"] = args.min_retweets
    if args.min_replies is not None:
        params["min_replies"] = args.min_replies
    if args.min_likes is not None:
        params["min_likes"] = args.min_likes
    return api_request("GET", "/twitter", params=params)


def cmd_x_post(args):
    return api_request("GET", "/twitter/post", params={"id": args.query})


def cmd_x_urls(args):
    params = {"urls": args.urls}
    return api_request("GET", "/twitter/urls", params=params)


def cmd_x_user(args):
    params = {
        "user": args.query,
        "query": args.extra_query or "",
        "count": args.count,
    }
    return api_request("GET", "/twitter/post/user", params=params)


def cmd_x_timeline(args):
    params = {
        "username": args.query,
        "count": args.count,
    }
    return api_request("GET", "/twitter/user/posts", params=params)


def cmd_x_retweeters(args):
    params = {
        "id": args.query,
    }
    if args.cursor:
        params["cursor"] = args.cursor
    return api_request("GET", "/twitter/post/retweeters", params=params)


def cmd_x_replies(args):
    params = {
        "user": args.query,
        "count": args.count,
        "query": args.extra_query or "",
    }
    return api_request("GET", "/twitter/replies", params=params)


def cmd_x_post_replies(args):
    params = {
        "post_id": args.query,
        "count": args.count,
        "query": args.extra_query or "",
    }
    return api_request("GET", "/twitter/replies/post", params=params)


COMMAND_HANDLERS = {
    "x": cmd_x,
    "x_post": cmd_x_post,
    "x_urls": cmd_x_urls,
    "x_user": cmd_x_user,
    "x_timeline": cmd_x_timeline,
    "x_retweeters": cmd_x_retweeters,
    "x_replies": cmd_x_replies,
    "x_post_replies": cmd_x_post_replies,
}


def format_tweets(data):
    lines = []
    if isinstance(data, str):
        return data
    if isinstance(data, dict) and "error" in data:
        return f"Error: {data['error']}"

    tweets = (
        data if isinstance(data, list) else data.get("tweets", data.get("results", []))
    )
    if not isinstance(tweets, list):
        tweets = [data] if isinstance(data, dict) else []

    for t in tweets[:20]:
        user = t.get("user", {})
        username = user.get("username", user.get("screen_name", "unknown"))
        name = user.get("name", username)
        text = t.get("text", t.get("full_text", ""))
        likes = t.get("like_count", t.get("favorite_count", 0))
        retweets = t.get("retweet_count", 0)
        date = t.get("created_at", "")

        lines.append(f"\n@{username} ({name}) - {date}")
        lines.append(f"  {text[:280]}")
        lines.append(f"  Likes: {likes} | Retweets: {retweets}")

        tweet_id = t.get("id", t.get("id_str", ""))
        if tweet_id:
            lines.append(f"  https://x.com/{username}/status/{tweet_id}")

    return "\n".join(lines) if lines else "No tweets found."


TEXT_FORMATTERS = {
    "x": format_tweets,
    "x_post": format_tweets,
    "x_urls": format_tweets,
    "x_user": format_tweets,
    "x_timeline": format_tweets,
    "x_retweeters": lambda d: json.dumps(d, indent=2),
    "x_replies": format_tweets,
    "x_post_replies": format_tweets,
}


def main():
    parser = argparse.ArgumentParser(
        description="Desearch X (Twitter) Search CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("command", choices=COMMANDS, help="Command to execute")
    parser.add_argument(
        "query", help="Search query, post ID, username, or URL (depending on command)"
    )
    parser.add_argument(
        "urls", nargs="*", help="Additional URLs (for x_urls command)"
    )

    parser.add_argument(
        "--count", "-n", type=int, default=None, help="Number of results"
    )

    # X search options
    parser.add_argument(
        "--sort",
        choices=["Top", "Latest"],
        default="Top",
        help="Sort order for X search",
    )
    parser.add_argument("--user", "-u", help="X/Twitter username filter")
    parser.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="End date (YYYY-MM-DD)")
    parser.add_argument("--lang", help="Language code (e.g., en, es)")
    parser.add_argument("--verified", action="store_true", help="Filter verified users")
    parser.add_argument(
        "--blue-verified", action="store_true", help="Filter blue verified users"
    )
    parser.add_argument(
        "--is-quote", action="store_true", help="Only tweets with quotes"
    )
    parser.add_argument(
        "--is-video", action="store_true", help="Only tweets with videos"
    )
    parser.add_argument(
        "--is-image", action="store_true", help="Only tweets with images"
    )
    parser.add_argument("--min-retweets", type=int, help="Minimum retweets")
    parser.add_argument("--min-replies", type=int, help="Minimum replies")
    parser.add_argument("--min-likes", type=int, help="Minimum likes")
    parser.add_argument("--cursor", help="Pagination cursor (for retweeters)")
    parser.add_argument(
        "--query", "-q", dest="extra_query", help="Additional query filter"
    )

    args = parser.parse_args()

    if args.command == "x_urls":
        args.urls = [args.query] + (args.urls or [])

    handler = COMMAND_HANDLERS[args.command]
    results = handler(args)

    if isinstance(results, str):
        print(results)
    else:
        print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
```

