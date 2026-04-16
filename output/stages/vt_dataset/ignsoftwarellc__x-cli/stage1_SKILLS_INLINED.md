---
name: x-cli
description: Full-featured X/Twitter toolkit — read, search, post, interact, DMs, lists, polls, trends. Cookie auth, proxy support, no API keys needed.
homepage: https://github.com/ignsoftwarellc/x-cli
metadata: {"clawdbot":{"emoji":"𝕏","requires":{"python":">=3.10","pip":["twikit"]}}}
---

# x-cli

Full-featured X/Twitter toolkit for OpenClaw agents. Powered by [twikit](https://github.com/d60/twikit) — no API keys required, cookie-based auth.

## Setup

```bash
pip install -r scripts/requirements.txt
cp config.example.json config.json
# Set cookies_file path or credentials in config.json
```

## Commands

### Read (`x_read.py`)
```bash
python scripts/x_read.py tweet <url-or-id>              # Read a tweet
python scripts/x_read.py user <username> --count 5       # User's tweets
python scripts/x_read.py timeline --count 20             # Home timeline (Following)
python scripts/x_read.py foryou --count 20               # For You timeline
python scripts/x_read.py thread <url-or-id>              # Read thread
python scripts/x_read.py replies <url-or-id> --count 20  # Replies to a tweet
python scripts/x_read.py mentions --count 10             # Your mentions
python scripts/x_read.py highlights <username>           # User's highlights
python scripts/x_read.py search-user "query" --count 10  # Search users
```

### Search (`x_search.py`)
```bash
python scripts/x_search.py "query" --count 10
python scripts/x_search.py "from:zerohedge gold" --count 5
```

### Post (`x_post.py`) — confirm with user first!
```bash
python scripts/x_post.py tweet "text"                    # Post tweet
python scripts/x_post.py tweet "text" --media ID1 ID2    # With media
python scripts/x_post.py tweet "text" --dry-run           # Preview only
python scripts/x_post.py reply <id> "text"                # Reply
python scripts/x_post.py quote <id> "text"                # Quote tweet
```

### Interact (`x_interact.py`)
```bash
python scripts/x_interact.py like <tweet>        # Like
python scripts/x_interact.py unlike <tweet>      # Unlike
python scripts/x_interact.py retweet <tweet>     # Retweet
python scripts/x_interact.py unretweet <tweet>   # Undo retweet
python scripts/x_interact.py bookmark <tweet>    # Bookmark
python scripts/x_interact.py unbookmark <tweet>  # Remove bookmark
python scripts/x_interact.py follow <username>   # Follow
python scripts/x_interact.py unfollow <username> # Unfollow
python scripts/x_interact.py delete <tweet>      # Delete tweet
python scripts/x_interact.py mute <username>     # Mute
python scripts/x_interact.py unmute <username>   # Unmute
python scripts/x_interact.py block <username>    # Block
python scripts/x_interact.py unblock <username>  # Unblock
```

### DMs (`x_dm.py`)
```bash
python scripts/x_dm.py send <username> "message"  # Send DM
python scripts/x_dm.py inbox --count 10            # Read inbox
```

### Extra (`x_extra.py`)
```bash
python scripts/x_extra.py trends                              # Trending
python scripts/x_extra.py trends --category news               # Category trends
python scripts/x_extra.py bookmarks --count 10                 # List bookmarks
python scripts/x_extra.py notifications --count 10             # Notifications
python scripts/x_extra.py user-info <username>                 # User profile
python scripts/x_extra.py followers <username> --count 20      # Followers
python scripts/x_extra.py following <username> --count 20      # Following
python scripts/x_extra.py upload <filepath>                    # Upload media
python scripts/x_extra.py schedule <timestamp> "text"          # Schedule tweet
python scripts/x_extra.py poll "A" "B" "C" --duration 1440    # Create poll
python scripts/x_extra.py list-create "name" --private         # Create list
python scripts/x_extra.py list-add <list-id> <username>        # Add to list
python scripts/x_extra.py list-remove <list-id> <username>     # Remove from list
python scripts/x_extra.py list-tweets <list-id> --count 20     # List tweets
```

### Auth (`x_auth.py`)
```bash
python scripts/x_auth.py check    # Check auth status
python scripts/x_auth.py whoami   # Current user
python scripts/x_auth.py login    # Login (uses config.json)
```

## Output
All commands: plain text by default, `--json` for structured JSON.

### Media & Reply Context
- Tweets with images/videos include media URLs in output (`🖼️` / `🎥`)
- Replies include `↩️ Reply to:` link to the original tweet
- Agent can fetch media URLs with `web_fetch` and analyze with vision

## Proxy (optional)
Set `"proxy": "http://user:pass@host:port"` in config.json.

## [Additional Markdown]

### README.md

# 𝕏 X-CLI

**X/Twitter toolkit for AI agents — No API key. No developer account. Just cookies.**

An open-source [OpenClaw](https://openclaw.ai) skill that gives AI agents full X/Twitter access. Read tweets, search, post, interact, manage lists, upload media, send DMs — all from the command line.

Powered by [twikit](https://github.com/d60/twikit).

---

## ⚡ Why X-CLI?

| Feature | X-CLI | Twitter API v2 | Bird CLI |
|---------|-------|---------------|----------|
| **Cost** | Free | $100+/mo | Free |
| **API Key** | Not needed | Required | Not needed |
| **Auth** | Cookie-based | OAuth 2.0 | Cookie-based |
| **Status** | ✅ Active | ✅ Active | ⚠️ Deprecated |
| **Server/VPS** | ✅ Works | ✅ Works | ⚠️ Needs browser |
| **Proxy** | ✅ Built-in | N/A | ❌ No |
| **Language** | Python | Any | Node.js |

---

## 📦 Installation

```bash
# Clone the repo
git clone https://github.com/ignsoftwarellc/x-cli.git
cd x-cli

# Install dependencies
pip install -r scripts/requirements.txt

# Create your config
cp config.example.json config.json
```

### 🤖 Or Let Your AI Agent Do It

If you're using an AI agent (OpenClaw, Claude Code, etc.), just say:

> "Install x-cli from https://github.com/ignsoftwarellc/x-cli — my X username is **your_username**, password is **your_password**."

Your agent will clone, install, configure, and authenticate automatically.

---

## 🔐 Authentication

X-CLI uses your browser cookies to authenticate — no API keys needed.

### Option 1: Login with credentials
```bash
python scripts/x_auth.py login --username your_user --password your_pass
# Cookies are saved automatically
```

### Option 2: Use existing cookies
If you already have a `cookies.json` file (e.g. from a browser export), place it in the project root.

### Option 3: Set credentials in config.json
```json
{
  "x_username": "your_username",
  "x_email": "your_email@example.com",
  "x_password": "your_password",
  "cookies_file": "cookies.json",
  "proxy": null,
  "language": "en-US"
}
```

### Verify your auth
```bash
python scripts/x_auth.py check
# ✅ Cookies: cookies.json (found)
# ✅ Authenticated as @your_username

python scripts/x_auth.py whoami
# @your_username (Your Name)
# Followers: 1234 | Following: 567
```

---

## 📖 All Commands

### 📰 Reading (`x_read.py`)

Read tweets, timelines, threads, mentions, replies, and more.

```bash
# Read a single tweet (URL or ID)
python scripts/x_read.py tweet https://x.com/elonmusk/status/123456

# Read a user's latest tweets
python scripts/x_read.py user jack --count 5

# Read your home timeline (Following tab)
python scripts/x_read.py timeline --count 20

# Read your For You timeline
python scripts/x_read.py foryou --count 20

# Read a full thread
python scripts/x_read.py thread https://x.com/user/status/123456

# Read replies to a tweet
python scripts/x_read.py replies https://x.com/user/status/123456 --count 10

# Read your mentions (people who replied to you)
python scripts/x_read.py mentions --count 10

# Read a user's highlighted tweets
python scripts/x_read.py highlights elonmusk --count 5

# Search for users
python scripts/x_read.py search-user "space engineer" --count 10
```

### 🔎 Searching (`x_search.py`)

Search tweets using X's advanced search syntax.

```bash
# Basic search
python scripts/x_search.py "artificial intelligence" --count 10

# From a specific user
python scripts/x_search.py "from:jack AI" --count 5

# With minimum likes
python scripts/x_search.py "#OpenSource min_faves:100"

# In a specific language
python scripts/x_search.py "yapay zeka lang:tr" --count 10
```

### ✏️ Posting (`x_post.py`)

Post tweets, reply, and quote.

```bash
# Post a tweet
python scripts/x_post.py tweet "Hello from X-CLI! 🚀"

# Preview without actually posting
python scripts/x_post.py tweet "Draft tweet" --dry-run

# Post with media (upload first, then attach)
python scripts/x_extra.py upload photo.jpg    # Returns media ID
python scripts/x_post.py tweet "Check this out!" --media abc123

# Reply to a tweet
python scripts/x_post.py reply https://x.com/user/status/123 "Great analysis!"

# Quote tweet
python scripts/x_post.py quote https://x.com/user/status/123 "Adding context..."
```

### 💬 Interactions (`x_interact.py`)

Like, retweet, bookmark, follow, and more.

```bash
# Like / Unlike
python scripts/x_interact.py like https://x.com/user/status/123
python scripts/x_interact.py unlike https://x.com/user/status/123

# Retweet / Undo retweet
python scripts/x_interact.py retweet https://x.com/user/status/123
python scripts/x_interact.py unretweet https://x.com/user/status/123

# Bookmark / Remove bookmark
python scripts/x_interact.py bookmark https://x.com/user/status/123
python scripts/x_interact.py unbookmark https://x.com/user/status/123

# Follow / Unfollow
python scripts/x_interact.py follow elonmusk
python scripts/x_interact.py unfollow elonmusk

# Mute / Unmute
python scripts/x_interact.py mute spambot
python scripts/x_interact.py unmute spambot

# Block / Unblock
python scripts/x_interact.py block annoying_user
python scripts/x_interact.py unblock annoying_user

# Delete your own tweet
python scripts/x_interact.py delete https://x.com/you/status/123
```

### 📩 Direct Messages (`x_dm.py`)

Send and read DMs.

```bash
# Send a DM
python scripts/x_dm.py send elonmusk "Hey, great tweet!"

# Read your DM inbox
python scripts/x_dm.py inbox --count 10
```

### 🧰 Extra Features (`x_extra.py`)

Trends, bookmarks, notifications, user info, media, lists, polls.

```bash
# Trending topics
python scripts/x_extra.py trends
python scripts/x_extra.py trends --category news        # news, sports, entertainment, for-you

# List your bookmarked tweets
python scripts/x_extra.py bookmarks --count 10

# Read notifications
python scripts/x_extra.py notifications --count 10

# User profile info
python scripts/x_extra.py user-info elonmusk

# List a user's followers / following
python scripts/x_extra.py followers elonmusk --count 20
python scripts/x_extra.py following elonmusk --count 20

# Upload media (image, video, gif)
python scripts/x_extra.py upload path/to/image.jpg

# Schedule a tweet (unix timestamp)
python scripts/x_extra.py schedule 1740000000 "Scheduled tweet!"

# Create a poll
python scripts/x_extra.py poll "Option A" "Option B" "Option C" --duration 1440

# Lists: create, manage, read
python scripts/x_extra.py list-create "Tech News" --private
python scripts/x_extra.py list-add 12345 jack
python scripts/x_extra.py list-remove 12345 jack
python scripts/x_extra.py list-tweets 12345 --count 20
```

---

## 📊 JSON Output

Every command supports `--json` for structured output, perfect for piping to other tools:

```bash
python scripts/x_read.py user jack --count 3 --json
```

```json
{
  "id": "123",
  "user": "jack",
  "text": "Exciting new update coming soon!",
  "favorite_count": 500,
  "media": [{"url": "https://pbs.twimg.com/media/abc.jpg", "type": "photo", "alt_text": null}],
  "reply_to": null
}
```

---

## 👁️ Media & Vision Support

Tweets containing images, videos, or GIFs automatically include media URLs in the output:

```
@NASA (NASA)
Perseverance rover captures new Mars panorama 🔴
❤️ 5200  🔁 1800  🔗 https://x.com/NASA/status/123
🖼️ https://pbs.twimg.com/media/abc123.jpg
```

An AI agent can:
1. See the media URL in the tweet output
2. Fetch the image using `web_fetch`
3. Analyze it with **vision** (charts, infographics, screenshots)
4. Respond contextually based on what it sees

### Reply Context

Replies include the original tweet ID so the agent knows *what* was replied to:

```
@user (User Name)
Amazing photo!
❤️ 12  🔁 2  🔗 https://x.com/user/status/789
↩️ Reply to: https://x.com/i/status/456
```

The agent reads the original tweet, understands context, and writes a relevant reply.

---

## 🌐 Proxy Support (Optional)

If you're running on a VPS or datacenter IP, a residential proxy is recommended:

```json
{
  "proxy": "http://username:password@host:port"
}
```

Without proxy, X-CLI connects directly — proxy is **not required**.

---

## 🧩 OpenClaw Integration

### As a global skill
```bash
cp -r x-cli ~/.openclaw/skills/x-cli
```

### As a workspace skill
```bash
cp -r x-cli ~/.openclaw/workspace/skills/x-cli
```

The agent uses `exec` tool to run commands:
```
Agent: "Let me check trending topics"
→ exec: python scripts/x_extra.py trends
→ Agent reads output and responds
```

---

## 📋 Full Command Summary

| Script | Commands |
|--------|----------|
| `x_read.py` | `tweet`, `user`, `timeline`, `foryou`, `thread`, `replies`, `mentions`, `highlights`, `search-user` |
| `x_search.py` | Search with advanced syntax |
| `x_post.py` | `tweet`, `reply`, `quote` (+ `--media`, `--dry-run`) |
| `x_interact.py` | `like`, `unlike`, `retweet`, `unretweet`, `bookmark`, `unbookmark`, `follow`, `unfollow`, `delete`, `mute`, `unmute`, `block`, `unblock` |
| `x_dm.py` | `send`, `inbox` |
| `x_extra.py` | `trends`, `bookmarks`, `notifications`, `user-info`, `followers`, `following`, `upload`, `schedule`, `poll`, `list-create`, `list-add`, `list-remove`, `list-tweets` |
| `x_auth.py` | `check`, `whoami`, `login` |

**Total: 40+ commands across 7 scripts.**

---

## ⚠️ Disclaimer

X-CLI uses X/Twitter's private web GraphQL endpoints via twikit. This is **not** an official API. X can change things anytime — expect potential breakage without notice. Use responsibly.

---

## 📄 Requirements

- Python ≥ 3.10
- twikit ≥ 2.0.0

## 📜 License

MIT — Free to use, modify, and distribute.

## 🙏 Credits

- [twikit](https://github.com/d60/twikit) — Python X/Twitter API wrapper
- [OpenClaw](https://openclaw.ai) — AI agent platform
- [IGN Software](https://github.com/ignsoftwarellc) — Built by IGN Software LLC


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ignsoftwarellc",
  "slug": "x-cli",
  "displayName": "X-CLI Toolkit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771534109339,
    "commit": "https://github.com/openclaw/skills/commit/833e6c23a3da2a18e01afd76a923a024f8619007"
  },
  "history": []
}
```

### config.example.json

```json
{
    "cookies_file": "cookies.json",
    "proxy": null,
    "x_username": "",
    "x_email": "",
    "x_password": "",
    "language": "en-US"
}
```

### scripts/requirements.txt

```text
twikit>=2.0.0
```

### scripts/x_auth.py

```python
#!/usr/bin/env python3
"""
x-cli auth — Manage X/Twitter authentication.

Usage:
  python x_auth.py check              Check auth status
  python x_auth.py whoami             Show current user
  python x_auth.py login              Login with config credentials
  python x_auth.py login --username USER --password PASS
"""

import argparse
import json
import sys

from x_utils import load_config, get_client, run, SKILL_DIR


async def cmd_check(args):
    config = load_config()
    cookies_path = SKILL_DIR / config.get("cookies_file", "cookies.json")
    proxy = config.get("proxy")

    print("𝕏 x-cli auth check")
    print("─" * 40)
    print(f"{'✅' if cookies_path.exists() else '❌'} Cookies: {cookies_path.name} {'(found)' if cookies_path.exists() else '(missing)'}")
    print(f"{'✅' if proxy else '⚪'} Proxy: {proxy.split('@')[-1] if proxy else 'none'}")
    print(f"{'✅' if config.get('x_username') else '⚪'} Username: {'configured' if config.get('x_username') else 'not set'}")

    if cookies_path.exists():
        try:
            client = await get_client(config)
            user = await client.user()
            print(f"\n✅ Authenticated as @{user.screen_name} ({user.name})")
        except Exception as e:
            print(f"\n⚠️ Cookies exist but auth failed: {e}")
    else:
        print("\n❌ Not authenticated. Run: python x_auth.py login")


async def cmd_whoami(args):
    client = await get_client()
    user = await client.user()
    if args.json:
        print(json.dumps({
            "id": user.id,
            "username": user.screen_name,
            "name": user.name,
            "followers": getattr(user, "followers_count", 0),
            "following": getattr(user, "following_count", 0),
        }, ensure_ascii=False))
    else:
        print(f"@{user.screen_name} ({user.name})")
        print(f"Followers: {getattr(user, 'followers_count', '?')} | Following: {getattr(user, 'following_count', '?')}")


async def cmd_login(args):
    config = load_config()

    username = args.username or config.get("x_username")
    password = args.password or config.get("x_password")
    email = args.email or config.get("x_email", username)

    if not username or not password:
        print("❌ Username and password required. Use --username/--password or set in config.json", file=sys.stderr)
        sys.exit(1)

    from twikit import Client
    proxy = config.get("proxy")
    lang = config.get("language", "en-US")
    client = Client(lang, proxy=proxy) if proxy else Client(lang)

    cookies_path = SKILL_DIR / config.get("cookies_file", "cookies.json")

    print(f"🔐 Logging in as {username}...")
    await client.login(
        auth_info_1=username,
        auth_info_2=email,
        password=password,
        cookies_file=str(cookies_path)
    )

    user = await client.user()
    print(f"✅ Logged in as @{user.screen_name}")
    print(f"🍪 Cookies saved to {cookies_path.name}")


def main():
    parser = argparse.ArgumentParser(description="x-cli auth — Manage X/Twitter auth")
    parser.add_argument("--json", action="store_true", help="JSON output")

    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("check", help="Check auth status")
    sub.add_parser("whoami", help="Show current user")

    p_login = sub.add_parser("login", help="Login to X")
    p_login.add_argument("--username", help="X username")
    p_login.add_argument("--password", help="X password")
    p_login.add_argument("--email", help="X email (defaults to username)")

    args = parser.parse_args()

    if args.command == "check":
        run(cmd_check(args))
    elif args.command == "whoami":
        run(cmd_whoami(args))
    elif args.command == "login":
        run(cmd_login(args))


if __name__ == "__main__":
    main()
```

### scripts/x_dm.py

```python
#!/usr/bin/env python3
"""
x-cli dm — Send and read Direct Messages.

Usage:
  python x_dm.py send <username> "message text"
  python x_dm.py inbox [--count N]
"""

import argparse

from x_utils import get_client, run


async def cmd_send(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    await client.send_dm(user.id, args.text)
    print(f"✅ DM sent to @{user.screen_name}: {args.text[:50]}...")


async def cmd_inbox(args):
    client = await get_client()
    conversations = await client.get_dm_history()
    count = 0
    for conv in conversations:
        if count >= args.count:
            break
        if hasattr(conv, "messages") and conv.messages:
            for msg in conv.messages[:1]:
                sender = msg.sender_id if hasattr(msg, "sender_id") else "?"
                text = msg.text if hasattr(msg, "text") else str(msg)
                print(f"💬 {sender}: {text}")
                if not args.json:
                    print("─" * 40)
                count += 1


def main():
    parser = argparse.ArgumentParser(description="x-cli dm — Direct Messages")
    parser.add_argument("--json", action="store_true", help="JSON output")

    sub = parser.add_subparsers(dest="command", required=True)

    p_send = sub.add_parser("send", help="Send a DM")
    p_send.add_argument("username", help="Recipient username")
    p_send.add_argument("text", help="Message text")

    p_inbox = sub.add_parser("inbox", help="Read DM inbox")
    p_inbox.add_argument("--count", type=int, default=10)

    args = parser.parse_args()

    if args.command == "send":
        run(cmd_send(args))
    elif args.command == "inbox":
        run(cmd_inbox(args))


if __name__ == "__main__":
    main()
```

### scripts/x_extra.py

```python
#!/usr/bin/env python3
"""
x-cli extra — Trends, bookmarks, notifications, user info, media, lists, polls.

Usage:
  python x_extra.py trends                            Trending topics
  python x_extra.py bookmarks [--count N]             List bookmarks
  python x_extra.py notifications [--count N]         Notifications
  python x_extra.py user-info <username>              User profile
  python x_extra.py followers <username> [--count N]  List followers
  python x_extra.py following <username> [--count N]  List following
  python x_extra.py upload <file-path>                Upload media
  python x_extra.py schedule <timestamp> "text"       Schedule tweet
  python x_extra.py poll "A" "B" "C" [--duration M]   Create poll
  python x_extra.py list-create <name>                Create list
  python x_extra.py list-add <list-id> <username>     Add to list
  python x_extra.py list-remove <list-id> <username>  Remove from list
  python x_extra.py list-tweets <list-id> [--count N] List tweets
"""

import argparse
import json
import sys
import time

from x_utils import load_config, get_client, format_tweet, run


async def cmd_trends(args):
    client = await get_client()
    category = getattr(args, "category", "trending") or "trending"
    trends = await client.get_trends(category)
    for i, trend in enumerate(trends[:20], 1):
        name = trend.name if hasattr(trend, "name") else str(trend)
        count = getattr(trend, "tweet_count", "")
        print(f"{i}. {name}" + (f" ({count})" if count else ""))


async def cmd_bookmarks(args):
    client = await get_client()
    bookmarks = await client.get_bookmarks(count=args.count)
    sep = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in bookmarks[:args.count]]
    print(sep.join(output) if output else "No bookmarks found.")


async def cmd_notifications(args):
    client = await get_client()
    notifs = await client.get_notifications("All")
    count = 0
    for n in notifs:
        if count >= args.count:
            break
        print(f"🔔 {n}")
        count += 1


async def cmd_user_info(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    data = {
        "id": user.id, "username": user.screen_name, "name": user.name,
        "bio": getattr(user, "description", ""),
        "followers": getattr(user, "followers_count", 0),
        "following": getattr(user, "following_count", 0),
        "tweets": getattr(user, "statuses_count", 0),
        "verified": getattr(user, "is_blue_verified", False),
        "created": str(getattr(user, "created_at", "")),
        "location": getattr(user, "location", ""),
    }
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"@{data['username']} ({data['name']})")
        print(f"📝 {data['bio']}")
        print(f"👥 {data['followers']} followers | {data['following']} following | {data['tweets']} tweets")
        if data["verified"]:
            print("✅ Verified")
        if data["location"]:
            print(f"📍 {data['location']}")


async def cmd_followers(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    followers = await client.get_user_followers(user.id, count=args.count)
    for f in followers[:args.count]:
        print(f"@{f.screen_name} ({f.name}) — {getattr(f, 'followers_count', '?')} followers")


async def cmd_following(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    following = await client.get_user_following(user.id, count=args.count)
    for f in following[:args.count]:
        print(f"@{f.screen_name} ({f.name})")


async def cmd_upload(args):
    client = await get_client()
    media_id = await client.upload_media(args.filepath, wait_for_completion=True)
    print(f"✅ Media uploaded: {media_id}")
    print(f"Use with: python x_post.py tweet \"text\" --media {media_id}")


async def cmd_schedule(args):
    client = await get_client()
    scheduled_id = await client.create_scheduled_tweet(
        scheduled_at=args.timestamp, text=args.text
    )
    t = time.strftime("%Y-%m-%d %H:%M", time.localtime(args.timestamp))
    print(f"⏰ Tweet scheduled for {t} (ID: {scheduled_id})")


async def cmd_poll(args):
    client = await get_client()
    card_uri = await client.create_poll(
        choices=args.choices, duration_minutes=args.duration
    )
    print(f"📊 Poll created: {card_uri}")
    print(f"Use with: python x_post.py tweet \"question?\" --poll-uri {card_uri}")


async def cmd_list_create(args):
    client = await get_client()
    lst = await client.create_list(
        name=args.name, description=args.description or "",
        is_private=args.private
    )
    print(f"📋 List created: {lst.id} — {args.name}")


async def cmd_list_add(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    await client.add_list_member(args.list_id, user.id)
    print(f"✅ Added @{user.screen_name} to list {args.list_id}")


async def cmd_list_remove(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.username.lstrip("@"))
    await client.remove_list_member(args.list_id, user.id)
    print(f"👋 Removed @{user.screen_name} from list {args.list_id}")


async def cmd_list_tweets(args):
    client = await get_client()
    tweets = await client.get_list_tweets(args.list_id, count=args.count)
    sep = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in tweets[:args.count]]
    print(sep.join(output) if output else "No tweets in this list.")


def main():
    parser = argparse.ArgumentParser(description="x-cli extra — Additional X/Twitter features")
    parser.add_argument("--json", action="store_true", help="JSON output")

    sub = parser.add_subparsers(dest="command", required=True)

    p_trends = sub.add_parser("trends", help="Trending topics")
    p_trends.add_argument("--category", choices=["trending", "for-you", "news", "sports", "entertainment"], default="trending")

    p_bm = sub.add_parser("bookmarks", help="List bookmarked tweets")
    p_bm.add_argument("--count", type=int, default=10)

    p_notif = sub.add_parser("notifications", help="Get notifications")
    p_notif.add_argument("--count", type=int, default=10)

    p_info = sub.add_parser("user-info", help="User profile info")
    p_info.add_argument("username")

    p_followers = sub.add_parser("followers", help="List followers")
    p_followers.add_argument("username")
    p_followers.add_argument("--count", type=int, default=20)

    p_following = sub.add_parser("following", help="List following")
    p_following.add_argument("username")
    p_following.add_argument("--count", type=int, default=20)

    p_upload = sub.add_parser("upload", help="Upload media file")
    p_upload.add_argument("filepath", help="Path to image/video/gif")

    p_sched = sub.add_parser("schedule", help="Schedule a tweet")
    p_sched.add_argument("timestamp", type=int, help="Unix timestamp")
    p_sched.add_argument("text", help="Tweet text")

    p_poll = sub.add_parser("poll", help="Create a poll")
    p_poll.add_argument("choices", nargs="+", help="Poll choices (2-4)")
    p_poll.add_argument("--duration", type=int, default=1440, help="Minutes (default: 24h)")

    p_lc = sub.add_parser("list-create", help="Create a list")
    p_lc.add_argument("name", help="List name")
    p_lc.add_argument("--description", default="")
    p_lc.add_argument("--private", action="store_true")

    p_la = sub.add_parser("list-add", help="Add user to list")
    p_la.add_argument("list_id")
    p_la.add_argument("username")

    p_lr = sub.add_parser("list-remove", help="Remove user from list")
    p_lr.add_argument("list_id")
    p_lr.add_argument("username")

    p_lt = sub.add_parser("list-tweets", help="Tweets from a list")
    p_lt.add_argument("list_id")
    p_lt.add_argument("--count", type=int, default=20)

    args = parser.parse_args()

    cmd_map = {
        "trends": cmd_trends, "bookmarks": cmd_bookmarks,
        "notifications": cmd_notifications, "user-info": cmd_user_info,
        "followers": cmd_followers, "following": cmd_following,
        "upload": cmd_upload, "schedule": cmd_schedule,
        "poll": cmd_poll, "list-create": cmd_list_create,
        "list-add": cmd_list_add, "list-remove": cmd_list_remove,
        "list-tweets": cmd_list_tweets,
    }
    run(cmd_map[args.command](args))


if __name__ == "__main__":
    main()
```

### scripts/x_interact.py

```python
#!/usr/bin/env python3
"""
x-cli interact — Like, retweet, bookmark, follow, and other interactions.

Usage:
  python x_interact.py like <tweet-id-or-url>
  python x_interact.py unlike <tweet-id-or-url>
  python x_interact.py retweet <tweet-id-or-url>
  python x_interact.py unretweet <tweet-id-or-url>
  python x_interact.py bookmark <tweet-id-or-url>
  python x_interact.py unbookmark <tweet-id-or-url>
  python x_interact.py follow <username>
  python x_interact.py unfollow <username>
  python x_interact.py delete <tweet-id-or-url>
  python x_interact.py mute <username>
  python x_interact.py unmute <username>
  python x_interact.py block <username>
  python x_interact.py unblock <username>
"""

import argparse
import re

from x_utils import get_client, run


def extract_tweet_id(url_or_id: str) -> str:
    match = re.search(r"/status/(\d+)", url_or_id)
    return match.group(1) if match else url_or_id


async def resolve_user(client, username: str):
    username = username.lstrip("@")
    return await client.get_user_by_screen_name(username)


async def cmd_like(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.favorite_tweet(tweet_id)
    print(f"❤️ Liked tweet {tweet_id}")

async def cmd_unlike(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.unfavorite_tweet(tweet_id)
    print(f"💔 Unliked tweet {tweet_id}")

async def cmd_retweet(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.retweet(tweet_id)
    print(f"🔁 Retweeted {tweet_id}")

async def cmd_unretweet(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.delete_retweet(tweet_id)
    print(f"↩️ Unretweeted {tweet_id}")

async def cmd_bookmark(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.bookmark_tweet(tweet_id)
    print(f"🔖 Bookmarked tweet {tweet_id}")

async def cmd_unbookmark(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.delete_bookmark(tweet_id)
    print(f"📄 Removed bookmark {tweet_id}")

async def cmd_follow(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.follow_user(user.id)
    print(f"✅ Following @{user.screen_name}")

async def cmd_unfollow(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.unfollow_user(user.id)
    print(f"👋 Unfollowed @{user.screen_name}")

async def cmd_delete(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    await client.delete_tweet(tweet_id)
    print(f"🗑️ Deleted tweet {tweet_id}")

async def cmd_mute(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.mute_user(user.id)
    print(f"🔇 Muted @{user.screen_name}")

async def cmd_unmute(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.unmute_user(user.id)
    print(f"🔊 Unmuted @{user.screen_name}")

async def cmd_block(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.block_user(user.id)
    print(f"🚫 Blocked @{user.screen_name}")

async def cmd_unblock(args):
    client = await get_client()
    user = await resolve_user(client, args.target)
    await client.unblock_user(user.id)
    print(f"✅ Unblocked @{user.screen_name}")


COMMANDS = {
    "like": cmd_like, "unlike": cmd_unlike,
    "retweet": cmd_retweet, "unretweet": cmd_unretweet,
    "bookmark": cmd_bookmark, "unbookmark": cmd_unbookmark,
    "follow": cmd_follow, "unfollow": cmd_unfollow,
    "delete": cmd_delete,
    "mute": cmd_mute, "unmute": cmd_unmute,
    "block": cmd_block, "unblock": cmd_unblock,
}


def main():
    parser = argparse.ArgumentParser(description="x-cli interact — X/Twitter interactions")
    parser.add_argument("command", choices=COMMANDS.keys(), help="Action to perform")
    parser.add_argument("target", help="Tweet URL/ID or @username")
    args = parser.parse_args()
    run(COMMANDS[args.command](args))


if __name__ == "__main__":
    main()
```

### scripts/x_post.py

```python
#!/usr/bin/env python3
"""
x-cli post — Post tweets, replies, and quotes on X/Twitter.

Usage:
  python x_post.py tweet "Hello world!"
  python x_post.py reply <tweet-id-or-url> "Nice analysis!"
  python x_post.py quote <tweet-id-or-url> "Adding context..."

Options:
  --json    Output posted tweet as JSON
  --dry-run Preview without posting
"""

import argparse
import json
import re

from x_utils import get_client, run


def extract_tweet_id(url_or_id: str) -> str:
    match = re.search(r"/status/(\d+)", url_or_id)
    return match.group(1) if match else url_or_id


async def cmd_tweet(args):
    client = await get_client()

    media_ids = args.media if hasattr(args, 'media') and args.media else None

    if args.dry_run:
        print(f"🔍 DRY RUN — would post:\n\n{args.text}\n\n({len(args.text)} chars)")
        if media_ids:
            print(f"📎 Media: {', '.join(media_ids)}")
        return

    result = await client.create_tweet(text=args.text, media_ids=media_ids)
    print(f"✅ Tweet posted: https://x.com/i/status/{result.id}" if not args.json
          else json.dumps({"id": result.id, "url": f"https://x.com/i/status/{result.id}"}))


async def cmd_reply(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)

    if args.dry_run:
        print(f"🔍 DRY RUN — would reply to {tweet_id}:\n\n{args.text}")
        return

    result = await client.create_tweet(text=args.text, reply_to=tweet_id)
    print(f"✅ Reply posted: https://x.com/i/status/{result.id}" if not args.json
          else json.dumps({"id": result.id, "reply_to": tweet_id}))


async def cmd_quote(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    tweet = await client.get_tweet_by_id(tweet_id)
    quote_url = f"https://x.com/{tweet.user.screen_name}/status/{tweet_id}"

    if args.dry_run:
        print(f"🔍 DRY RUN — would quote {quote_url}:\n\n{args.text}")
        return

    result = await client.create_tweet(text=args.text, attachment_url=quote_url)
    print(f"✅ Quote posted: https://x.com/i/status/{result.id}" if not args.json
          else json.dumps({"id": result.id, "quoted": tweet_id}))


def main():
    parser = argparse.ArgumentParser(description="x-cli post — Post to X/Twitter")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--dry-run", action="store_true", help="Preview without posting")

    sub = parser.add_subparsers(dest="command", required=True)

    p_tweet = sub.add_parser("tweet", help="Post a new tweet")
    p_tweet.add_argument("text", help="Tweet text")
    p_tweet.add_argument("--media", nargs="+", help="Media IDs (from x_extra.py upload)")

    p_reply = sub.add_parser("reply", help="Reply to a tweet")
    p_reply.add_argument("target", help="Tweet URL or ID to reply to")
    p_reply.add_argument("text", help="Reply text")

    p_quote = sub.add_parser("quote", help="Quote a tweet")
    p_quote.add_argument("target", help="Tweet URL or ID to quote")
    p_quote.add_argument("text", help="Quote text")

    args = parser.parse_args()

    if args.command == "tweet":
        run(cmd_tweet(args))
    elif args.command == "reply":
        run(cmd_reply(args))
    elif args.command == "quote":
        run(cmd_quote(args))


if __name__ == "__main__":
    main()
```

### scripts/x_read.py

```python
#!/usr/bin/env python3
"""
x-cli read — Read tweets, timelines, threads, mentions, replies, and user search.

Usage:
  python x_read.py tweet <url-or-id>              Read a single tweet
  python x_read.py user <username> [--count N]     Read user's latest tweets
  python x_read.py timeline [--count N]            Read home timeline (Following)
  python x_read.py foryou [--count N]              Read For You timeline
  python x_read.py thread <url-or-id>              Read a thread
  python x_read.py replies <url-or-id> [--count N] Read replies to a tweet
  python x_read.py mentions [--count N]            Read your mentions
  python x_read.py highlights <username> [--count]  Read user's highlights
  python x_read.py search-user <query> [--count N] Search for users

Options:
  --count N    Number of results (default: 5)
  --json       Output as JSON
"""

import argparse
import json
import re
import sys

from x_utils import load_config, get_client, format_tweet, run


def extract_tweet_id(url_or_id: str) -> str:
    match = re.search(r"/status/(\d+)", url_or_id)
    return match.group(1) if match else url_or_id


def format_user(user, json_mode=False) -> str:
    data = {
        "id": user.id,
        "username": user.screen_name,
        "name": user.name,
        "bio": getattr(user, "description", ""),
        "followers": getattr(user, "followers_count", 0),
    }
    if json_mode:
        return json.dumps(data, ensure_ascii=False)
    return f"@{data['username']} ({data['name']}) — {data['followers']} followers\n  {data['bio'][:100]}"


async def cmd_tweet(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    tweet = await client.get_tweet_by_id(tweet_id)
    print(format_tweet(tweet, args.json))


async def cmd_user(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.target.lstrip("@"))
    tweets = await client.get_user_tweets(user.id, "Tweets", count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in tweets[:args.count]]
    print(separator.join(output))


async def cmd_timeline(args):
    client = await get_client()
    tweets = await client.get_latest_timeline(count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in tweets[:args.count]]
    print(separator.join(output))


async def cmd_foryou(args):
    client = await get_client()
    tweets = await client.get_timeline(count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in tweets[:args.count]]
    print(separator.join(output))


async def cmd_thread(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    tweet = await client.get_tweet_by_id(tweet_id)
    print(format_tweet(tweet, args.json))
    if not args.json:
        print("\n" + "─" * 50)
    try:
        replies = await client.get_tweet_replies(tweet_id)
        for reply in replies:
            if reply.user and reply.user.screen_name == tweet.user.screen_name:
                if not args.json:
                    print()
                print(format_tweet(reply, args.json))
    except Exception:
        pass


async def cmd_replies(args):
    client = await get_client()
    tweet_id = extract_tweet_id(args.target)
    replies = await client.get_tweet_replies(tweet_id)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(r, args.json) for r in replies[:args.count]]
    print(separator.join(output) if output else "No replies found.")


async def cmd_mentions(args):
    client = await get_client()
    notifs = await client.get_notifications("Mentions")
    count = 0
    for n in notifs:
        if count >= args.count:
            break
        if hasattr(n, "tweet") and n.tweet:
            print(format_tweet(n.tweet, args.json))
        else:
            print(f"🔔 {n}")
        if not args.json:
            print("─" * 50)
        count += 1
    if count == 0:
        print("No mentions found.")


async def cmd_highlights(args):
    client = await get_client()
    user = await client.get_user_by_screen_name(args.target.lstrip("@"))
    tweets = await client.get_user_highlights_tweets(user.id, count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = [format_tweet(t, args.json) for t in tweets[:args.count]]
    print(separator.join(output) if output else "No highlights found.")


async def cmd_search_user(args):
    client = await get_client()
    users = await client.search_user(args.query, count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 30 + "\n"
    output = [format_user(u, args.json) for u in users[:args.count]]
    print(separator.join(output) if output else "No users found.")


def main():
    parser = argparse.ArgumentParser(description="x-cli read — Read from X/Twitter")
    parser.add_argument("--json", action="store_true", help="JSON output")

    sub = parser.add_subparsers(dest="command", required=True)

    p_tweet = sub.add_parser("tweet", help="Read a single tweet")
    p_tweet.add_argument("target", help="Tweet URL or ID")

    p_user = sub.add_parser("user", help="Read user's latest tweets")
    p_user.add_argument("target", help="Username")
    p_user.add_argument("--count", type=int, default=5)

    p_tl = sub.add_parser("timeline", help="Read home timeline (Following)")
    p_tl.add_argument("--count", type=int, default=20)

    p_fy = sub.add_parser("foryou", help="Read For You timeline")
    p_fy.add_argument("--count", type=int, default=20)

    p_thread = sub.add_parser("thread", help="Read a thread")
    p_thread.add_argument("target", help="Tweet URL or ID")

    p_replies = sub.add_parser("replies", help="Read replies to a tweet")
    p_replies.add_argument("target", help="Tweet URL or ID")
    p_replies.add_argument("--count", type=int, default=20)

    p_mentions = sub.add_parser("mentions", help="Read your mentions")
    p_mentions.add_argument("--count", type=int, default=10)

    p_hl = sub.add_parser("highlights", help="Read user's highlights")
    p_hl.add_argument("target", help="Username")
    p_hl.add_argument("--count", type=int, default=10)

    p_su = sub.add_parser("search-user", help="Search for users")
    p_su.add_argument("query", help="Search query")
    p_su.add_argument("--count", type=int, default=10)

    args = parser.parse_args()

    cmd_map = {
        "tweet": cmd_tweet, "user": cmd_user,
        "timeline": cmd_timeline, "foryou": cmd_foryou,
        "thread": cmd_thread, "replies": cmd_replies,
        "mentions": cmd_mentions, "highlights": cmd_highlights,
        "search-user": cmd_search_user,
    }
    run(cmd_map[args.command](args))


if __name__ == "__main__":
    main()
```

### scripts/x_search.py

```python
#!/usr/bin/env python3
"""
x-cli search — Search tweets on X/Twitter.

Usage:
  python x_search.py "query" [--count N] [--json]

Advanced queries:
  python x_search.py "from:zerohedge gold"
  python x_search.py "CPI inflation lang:en"
  python x_search.py "#Bitcoin min_faves:100"
"""

import argparse
import json

from x_utils import get_client, format_tweet, run


async def cmd_search(args):
    client = await get_client()
    tweets = await client.search_tweet(args.query, product="Latest", count=args.count)
    separator = "\n" if args.json else "\n" + "─" * 50 + "\n"
    output = []
    for tweet in tweets[:args.count]:
        output.append(format_tweet(tweet, args.json))

    if not output:
        print("No results found." if not args.json else json.dumps({"results": []}))
        return

    print(separator.join(output))


def main():
    parser = argparse.ArgumentParser(description="x-cli search — Search X/Twitter")
    parser.add_argument("query", help="Search query (supports X advanced search syntax)")
    parser.add_argument("--count", type=int, default=10, help="Number of results (default: 10)")
    parser.add_argument("--json", action="store_true", help="JSON output")

    args = parser.parse_args()
    run(cmd_search(args))


if __name__ == "__main__":
    main()
```

### scripts/x_utils.py

```python
"""
x-cli shared utilities — config loading, client init, output formatting.
"""

import asyncio
import json
import sys
from pathlib import Path
from twikit import Client

SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
CONFIG_PATH = SKILL_DIR / "config.json"


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        print("❌ config.json not found. Copy config.example.json → config.json", file=sys.stderr)
        sys.exit(1)
    with open(CONFIG_PATH) as f:
        return json.load(f)


async def get_client(config: dict = None) -> Client:
    if config is None:
        config = load_config()

    proxy = config.get("proxy")
    lang = config.get("language", "en-US")
    client = Client(lang, proxy=proxy) if proxy else Client(lang)

    cookies_path = SKILL_DIR / config.get("cookies_file", "cookies.json")

    if cookies_path.exists():
        client.load_cookies(str(cookies_path))
    elif config.get("x_username") and config.get("x_password"):
        await client.login(
            auth_info_1=config["x_username"],
            auth_info_2=config.get("x_email", config["x_username"]),
            password=config["x_password"],
            cookies_file=str(cookies_path)
        )
    else:
        print("❌ No cookies.json and no login credentials in config.json", file=sys.stderr)
        sys.exit(1)

    return client


def format_tweet(tweet, json_mode=False) -> str:
    # Extract media URLs
    media_urls = []
    if hasattr(tweet, "media") and tweet.media:
        for m in tweet.media:
            url = getattr(m, "media_url_https", None) or getattr(m, "url", None)
            if url:
                media_urls.append({
                    "url": url,
                    "type": getattr(m, "type", "photo"),
                    "alt_text": getattr(m, "ext_alt_text", None),
                })
            # Video: get highest quality variant
            if hasattr(m, "video_info") and m.video_info:
                variants = m.video_info.get("variants", [])
                mp4s = [v for v in variants if v.get("content_type") == "video/mp4"]
                if mp4s:
                    best = max(mp4s, key=lambda v: v.get("bitrate", 0))
                    media_urls.append({"url": best["url"], "type": "video", "alt_text": None})

    # Extract reply context
    reply_to = getattr(tweet, "in_reply_to_tweet_id", None)

    data = {
        "id": tweet.id,
        "user": tweet.user.screen_name if tweet.user else "unknown",
        "name": tweet.user.name if tweet.user else "unknown",
        "text": tweet.text,
        "created_at": str(tweet.created_at) if hasattr(tweet, "created_at") else None,
        "url": f"https://x.com/{tweet.user.screen_name}/status/{tweet.id}" if tweet.user else None,
        "retweet_count": getattr(tweet, "retweet_count", 0),
        "favorite_count": getattr(tweet, "favorite_count", 0),
        "media": media_urls if media_urls else None,
        "reply_to": reply_to,
    }
    if json_mode:
        return json.dumps(data, ensure_ascii=False)

    lines = [
        f"@{data['user']} ({data['name']})",
        f"{data['text']}",
        f"❤️ {data['favorite_count']}  🔁 {data['retweet_count']}  🔗 {data['url']}",
    ]
    if data["created_at"]:
        lines.insert(0, f"📅 {data['created_at']}")
    if reply_to:
        lines.append(f"↩️ Reply to: https://x.com/i/status/{reply_to}")
    if media_urls:
        for m in media_urls:
            emoji = "🖼️" if m["type"] == "photo" else "🎥" if m["type"] == "video" else "📎"
            alt = f' — "{m["alt_text"]}"' if m["alt_text"] else ""
            lines.append(f"{emoji} {m['url']}{alt}")
    return "\n".join(lines)


def run(coro):
    """Run async function."""
    asyncio.run(coro)
```

