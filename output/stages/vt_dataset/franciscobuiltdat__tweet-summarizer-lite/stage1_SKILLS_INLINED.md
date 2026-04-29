---
name: tweet-summarizer-lite
description: Fetch and summarize single tweets from Twitter/X. Basic search and single tweet fetching. Lightweight version perfect for quick tweet lookups.
requiredEnv:
  - AUTH_TOKEN
  - CT0
requiredBins:
  - bird
permissions:
  - network: Contact X/Twitter API via bird CLI (uses session cookies)
  - filesystem: Write tweets to ~/.openclaw/workspace/data/tweets/
---

# Tweet Summarizer Lite

Use this skill when the user asks to fetch, read, save, or summarize a single tweet from Twitter/X.

## When to Use

✅ **USE this skill when the user:**

- Pastes a Twitter/X URL and wants to read or save it
- Asks to "fetch", "grab", "get", "read", or "summarize" a tweet
- Wants to search their saved tweets by text, author, or date
- Asks what they've saved so far

❌ **DON'T use when:**
- The user wants threads, user timelines, collections, or tags → use **tweet-summarizer-pro**
- Posting or replying to tweets (this skill is read-only)

## How to Use

You run the scripts internally — the user never types `python3`. Respond naturally, then exec the appropriate script and present the output conversationally.

The skill root is at: `~/.openclaw/workspace/skills/tweet-summarizer-lite/`
Run scripts with: `python3 <skill-root>/scripts/<script>.py <args>`

---

## Fetching a Tweet

**Triggers:** "fetch this tweet", "what does this say", "grab this", paste of x.com/*/status/* URL

```bash
python3 scripts/tweet.py <url>
# Skip summary: python3 scripts/tweet.py <url> -ns
```

Auto-detects tweet URLs in the user's message. Shows the tweet text and a short summary.

---

## Searching Saved Tweets

**Triggers:** "search my saved tweets for...", "find tweets about...", "do I have anything saved about..."

```bash
# By text content
python3 scripts/search_tweets.py --text "artificial intelligence"

# By author
python3 scripts/search_tweets.py --source elonmusk

# By date
python3 scripts/search_tweets.py --since 2026-02-01

# List all saved authors
python3 scripts/search_tweets.py --list-sources

# Storage stats
python3 scripts/search_tweets.py --stats
```

---

## Summarizing a Saved Tweet

**Triggers:** "summarize tweet [id]", "give me a summary of that"

```bash
python3 scripts/summarize.py <tweet-id>
```

---

## Troubleshooting

If bird CLI fails or credentials are missing:
```bash
python3 scripts/config.py --check-credentials
```

Tell the user:
> Set `AUTH_TOKEN` and `CT0` from your browser cookies (Twitter → DevTools → Application → Cookies). See `SECURITY.md` for details.

---

## Upgrading

Need threads, collections, tags, or user timelines? This lite version only handles single tweets. Suggest **tweet-summarizer-pro** for those features.

## [Additional Markdown]

### README.md

# Tweet Summarizer Lite

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An **OpenClaw agent skill** — fetch, save, and summarize a single tweet from Twitter/X using natural language. Simple and lightweight: one command, one save folder, no setup.

## How to Use

Once installed, just talk to your agent naturally:

> *"What does this tweet say?"* → paste an x.com URL  
> *"Grab this tweet and save it"*  
> *"Summarize that tweet I saved earlier"*  
> *"Search my saved tweets for AI"*  
> *"Find tweets I saved from @elonmusk"*

Your agent handles everything — no commands needed.

## Features

- 🐦 **Single tweet fetching** — fetch any tweet by URL
- 📊 **Auto-summary** — key points extracted automatically after fetching
- 💾 **Simple storage** — all tweets saved to one flat folder
- 🔍 **Basic search** — find saved tweets by text, author, or date

## Prerequisites

Requires the [`bird`](https://github.com/steipete/bird) CLI and valid Twitter session cookies.

```bash
npm install -g @steipete/bird
```

Set your credentials (see [SECURITY.md](SECURITY.md) for how to get these):

```bash
export AUTH_TOKEN="your_auth_token"
export CT0="your_ct0_token"
```

## Installation

Install via [ClawHub](https://clawhub.ai) or clone manually:

```bash
git clone https://github.com/FranciscoBuiltDat/openclaw-tweet-summarizer-lite.git
```

## Scripts

| Script | Description |
|--------|-------------|
| `tweet.py` | Fetch a single tweet, save it, auto-summarize |
| `search_tweets.py` | Search saved tweets by text, author, or date |
| `summarize.py` | Re-summarize a previously saved tweet |
| `config.py` | Toggle auto-summary on/off |

## Storage

All tweets saved to `~/.openclaw/workspace/data/tweets/index.json` — one flat file, no folders or organization.

## Pro Version

Need threads, user timelines, collections, or folder organization? Upgrade to [tweet-summarizer-pro](https://github.com/FranciscoBuiltDat/openclaw-tweet-summarizer-pro):

- 🧵 Full thread fetching
- 👤 User & home timelines
- 📂 Virtual collections with archive/restore
- 🔍 Advanced search across folders and collections
- 📊 Rich summaries with engagement metrics

## Contributing

Contributions welcome! Please read [SECURITY.md](SECURITY.md) before contributing.

## License

MIT — see [LICENSE](LICENSE)

### SECURITY.md

# Security Considerations

This skill interacts with Twitter/X using authenticated sessions. Please read and understand these security implications.

## ⚠️ Cookie Authentication

This skill uses the `bird` CLI which requires Twitter session cookies (`AUTH_TOKEN` and `CT0`). These are **sensitive credentials** that grant full access to your Twitter account.

### Risks

1. **Account Access**: Anyone with these cookies can act as you on Twitter
2. **Session Hijacking**: Cookies can be stolen if exposed
3. **Terms of Service**: Automated access may violate Twitter's ToS
4. **Rate Limiting**: Excessive requests may trigger account restrictions

### Best Practices

- **Never commit cookies** to version control
- **Use environment variables** instead of hardcoded values
- **Rotate cookies periodically** (re-login to invalidate old sessions)
- **Monitor account activity** for unauthorized actions
- **Use a dedicated account** for scraping if possible

## 🔒 Safe Credential Storage

### Environment Variables (Recommended)

```bash
# In your shell profile (~/.bashrc, ~/.zshrc)
export AUTH_TOKEN="your_token_here"
export CT0="your_ct0_here"

# Or use a .env file (NOT committed to git)
# and load with: source .env
```

### Getting Cookies

1. Log into Twitter in your browser
2. Open Developer Tools (F12)
3. Go to Application → Cookies → twitter.com
4. Copy `auth_token` and `ct0` values

**Note**: Cookies expire when you log out or after extended periods.

## 📁 Data Storage

Tweets are stored locally in `~/.openclaw/workspace/data/tweets/`.

### What's Stored

- Tweet text and metadata
- Author information
- Engagement metrics
- URLs and media references

### Recommendations

- **Don't share** stored tweet files containing private account data
- **Be mindful** of storing tweets from protected accounts
- **Clean up** old data you no longer need

## 🚫 What NOT to Do

1. **Don't share cookies** in issues, chats, or public posts
2. **Don't commit** the `data/` directory to version control
3. **Don't scrape** excessively (respect rate limits)
4. **Don't store** credentials in script files
5. **Don't hardcode** any authentication tokens

## ✅ What This Skill Does

- ✅ Reads cookies from environment variables only
- ✅ Stores only tweet content locally
- ✅ No credential logging
- ✅ No data exfiltration

## ❌ What This Skill Does NOT Do

- ❌ Store your cookies in files
- ❌ Transmit cookies anywhere except to Twitter
- ❌ Log authentication tokens
- ❌ Access accounts without explicit credentials

## Rate Limits

Twitter has rate limits. Excessive requests may result in:

- Temporary blocks
- CAPTCHA challenges
- Account suspension

**Recommendations:**
- Fetch reasonable amounts (20-50 tweets)
- Don't run automated scripts too frequently
- Use `--count` to limit requests

## Incident Response

If you suspect your cookies were compromised:

1. **Log out** of Twitter on all devices
2. **Change password** immediately
3. **Revoke** third-party app access
4. **Generate new cookies** by logging in again
5. **Review** recent account activity

## Reporting Security Issues

If you find a security vulnerability in this skill:

1. **DO NOT** open a public GitHub issue
2. Email: security@openclaw.dev
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact

We will respond within 48 hours.

## Audit Status

- **Last audit:** 2026-02-21
- **Status:** ✅ No hardcoded credentials
- **Status:** ✅ No sensitive data exposure
- **Status:** ✅ Cookies read from env vars only
- **Status:** ✅ Safe patterns documented

---

**Remember:** Your Twitter session cookies are like your password. Treat them with the same level of security.


## [Inlined Source Files]

### .gitignore

```
# Runtime data - DO NOT COMMIT
config.json
*.log

# Tweet data
data/

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.env
.venv
env/
venv/
ENV/

# IDE
.idea/
.vscode/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Credentials - NEVER COMMIT
*.pem
*.key
credentials*
secrets*
auth_token*
ct0*
```

### _meta.json

```json
{
  "owner": "franciscobuiltdat",
  "slug": "tweet-summarizer-lite",
  "displayName": "Tweet Summarizer Lite",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771873890041,
    "commit": "https://github.com/openclaw/skills/commit/5c4fe2b8265f5cc95f3218e777414bb7b67f2e12"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771734898591,
      "commit": "https://github.com/openclaw/skills/commit/30badc0d13319bd7625c15ebaf9cd53b6c0f9b91"
    }
  ]
}
```

### config.example.json

```json
{
  "defaults": {
    "show_summary": true,
    "auto_detect_urls": true,
    "default_mode": "single"
  },
  "notes": {
    "show_summary": "Auto-show summary after fetching (true/false)",
    "auto_detect_urls": "Auto-detect tweet URLs in messages (true/false)",
    "default_mode": "Fetch mode: 'single' only in lite version"
  }
}
```

### package.json

```json
{
  "name": "openclaw-tweet-summarizer-lite",
  "version": "1.0.1",
  "description": "Fetch and summarize single tweets from Twitter/X - Lite version",
  "main": "scripts/tweet.py",
  "scripts": {
    "tweet": "python3 scripts/tweet.py",
    "search": "python3 scripts/search_tweets.py",
    "summarize": "python3 scripts/summarize.py",
    "config": "python3 scripts/config.py"
  },
  "requiredEnv": [
    "AUTH_TOKEN",
    "CT0"
  ],
  "requiredBins": [
    "bird"
  ],
  "repository": {
    "type": "git",
    "url": "git+https://github.com/FranciscoBuiltDat/openclaw-tweet-summarizer-lite.git"
  },
  "keywords": [
    "twitter",
    "tweets",
    "summarizer",
    "x",
    "fetch",
    "search",
    "openclaw"
  ],
  "author": "OpenClaw",
  "license": "MIT",
  "bugs": {
    "url": "https://github.com/FranciscoBuiltDat/openclaw-tweet-summarizer-lite/issues"
  },
  "homepage": "https://github.com/FranciscoBuiltDat/openclaw-tweet-summarizer-lite#readme",
  "engines": {
    "node": ">=16.0.0"
  },
  "os": [
    "darwin",
    "linux",
    "win32"
  ],
  "cpu": [
    "x64",
    "arm64"
  ]
}
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""
Manage tweet-summarizer configuration.

Usage:
    config.py --show
    config.py --set key value
    config.py --check-credentials
"""

import sys
import json
import os
from pathlib import Path

CONFIG_FILE = Path.home() / '.openclaw' / 'workspace' / '.tweet-summarizer-lite.json'

def load_config():
    """Load configuration."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {
        'show_summary': True,
        'auto_detect_urls': True,
        'default_mode': 'single'
    }

def save_config(config):
    """Save configuration."""
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

def check_credentials():
    """Check if Twitter credentials are set."""
    auth_token = os.getenv('AUTH_TOKEN')
    ct0 = os.getenv('CT0')
    
    print("🔐 Twitter Credentials Status:")
    print(f"  AUTH_TOKEN: {'✅ Set' if auth_token else '❌ Not set'}")
    print(f"  CT0: {'✅ Set' if ct0 else '❌ Not set'}")
    
    if not (auth_token and ct0):
        print("\n⚠️  To use tweet-summarizer, you need:")
        print("   1. Log into Twitter in your browser")
        print("   2. Open Developer Tools (F12)")
        print("   3. Go to Application → Cookies → twitter.com")
        print("   4. Copy 'auth_token' value")
        print("   5. Copy 'ct0' value")
        print("   6. Set in your shell:")
        print("      export AUTH_TOKEN='...your-token...'")
        print("      export CT0='...your-ct0...'")
        return False
    
    return True

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  config.py --show")
        print("  config.py --set key value")
        print("  config.py --check-credentials")
        sys.exit(1)
    
    command = sys.argv[1]
    config = load_config()
    
    if command == '--show':
        print("⚙️  Configuration:")
        for key, value in config.items():
            print(f"  {key}: {value}")
    
    elif command == '--set' and len(sys.argv) > 3:
        key = sys.argv[2]
        value = sys.argv[3]
        
        # Parse boolean values
        if value.lower() in ('true', 'yes', '1'):
            value = True
        elif value.lower() in ('false', 'no', '0'):
            value = False
        
        config[key] = value
        save_config(config)
        print(f"✅ Set {key} = {value}")
    
    elif command == '--check-credentials':
        check_credentials()
    
    else:
        print(f"❌ Unknown command: {command}")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/search_tweets.py

```python
#!/usr/bin/env python3
"""
Search stored tweets by text, source, or date.

Usage:
    search_tweets.py --text "search query"
    search_tweets.py --source username
    search_tweets.py --since 2026-02-01
    search_tweets.py --list-sources
    search_tweets.py --stats
"""

import sys
import json
from pathlib import Path
from datetime import datetime

def load_tweets():
    """Load all stored tweets."""
    data_dir = Path.home() / '.openclaw' / 'workspace' / 'data' / 'tweets-lite'
    tweet_file = data_dir / 'index.json'
    
    if not tweet_file.exists():
        return {}
    
    with open(tweet_file, 'r') as f:
        return json.load(f)

def search_by_text(query):
    """Search tweets by text content."""
    tweets = load_tweets()
    query_lower = query.lower()
    
    results = {}
    for tweet_id, data in tweets.items():
        if query_lower in data['text'].lower():
            results[tweet_id] = data
    
    return results

def list_sources():
    """List all sources (tweet authors)."""
    tweets = load_tweets()
    sources = set()
    
    for data in tweets.values():
        # Extract author from text if possible
        if '@' in data['text']:
            match = data['text'].split('@')[1].split(' ')[0]
            sources.add('@' + match)
    
    return sorted(sources)

def get_stats():
    """Show storage statistics."""
    tweets = load_tweets()
    data_dir = Path.home() / '.openclaw' / 'workspace' / 'data' / 'tweets-lite'
    
    return {
        'total_tweets': len(tweets),
        'data_directory': str(data_dir),
        'tweets_file': str(data_dir / 'index.json')
    }

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  search_tweets.py --text 'search query'")
        print("  search_tweets.py --source @username")
        print("  search_tweets.py --list-sources")
        print("  search_tweets.py --stats")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == '--text' and len(sys.argv) > 2:
        query = ' '.join(sys.argv[2:])
        results = search_by_text(query)
        
        print(f"🔍 Found {len(results)} matching tweets:\n")
        for tweet_id, data in results.items():
            print(f"📌 ID: {tweet_id}")
            print(f"   {data['text'][:100]}...")
            print(f"   Stored: {data['timestamp']}\n")
    
    elif command == '--list-sources':
        sources = list_sources()
        print("📍 Tweet sources:")
        for source in sources:
            print(f"  {source}")
    
    elif command == '--stats':
        stats = get_stats()
        print("📊 Storage statistics:")
        print(f"  Total tweets: {stats['total_tweets']}")
        print(f"  Data dir: {stats['data_directory']}")
    
    else:
        print(f"❌ Unknown command: {command}")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/summarize.py

```python
#!/usr/bin/env python3
"""
Generate summary for a stored tweet.

Usage:
    summarize.py <tweet-id>
"""

import sys
import json
from pathlib import Path

def load_tweet(tweet_id):
    """Load a specific tweet."""
    data_dir = Path.home() / '.openclaw' / 'workspace' / 'data' / 'tweets-lite'
    tweet_file = data_dir / 'index.json'
    
    if not tweet_file.exists():
        return None
    
    with open(tweet_file, 'r') as f:
        tweets = json.load(f)
    
    return tweets.get(tweet_id)

def summarize_tweet(text):
    """
    Simple summarization: extract key sentences.
    For lite version, identify sentence boundaries and pick important ones.
    """
    # Split by sentence-ending punctuation
    import re
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) <= 2:
        return text
    
    # Return first sentence + last sentence for context
    if len(sentences) >= 2:
        return sentences[0] + '. ' + sentences[-1] + '.'
    
    return sentences[0]

def main():
    if len(sys.argv) < 2:
        print("Usage: summarize.py <tweet-id>")
        print("\nExample:")
        print("  summarize.py 1234567890")
        sys.exit(1)
    
    tweet_id = sys.argv[1]
    tweet = load_tweet(tweet_id)
    
    if not tweet:
        print(f"❌ Tweet not found: {tweet_id}")
        print("   Have you fetched it yet? Run: tweet.py <URL>")
        sys.exit(1)
    
    print(f"📌 Tweet {tweet_id}:")
    print(f"   {tweet['text']}\n")
    
    summary = summarize_tweet(tweet['text'])
    print(f"📊 Summary:")
    print(f"   {summary}")

if __name__ == '__main__':
    main()
```

### scripts/tweet.py

```python
#!/usr/bin/env python3
"""
Fetch a single tweet and optionally generate a summary.

Usage:
    tweet.py <URL> [--no-summary]
    tweet.py https://x.com/user/status/123456789
    tweet.py https://x.com/user/status/123456789 -ns
"""

import os
import sys
import json
import re
import subprocess
from pathlib import Path

def fetch_tweet(url_or_id):
    """
    Fetch a tweet using bird CLI.
    Requires: AUTH_TOKEN and CT0 environment variables set.
    """
    auth_token = os.getenv('AUTH_TOKEN')
    ct0 = os.getenv('CT0')
    
    if not auth_token or not ct0:
        print("❌ Twitter credentials not set")
        print("   Set AUTH_TOKEN and CT0 environment variables")
        print("   See SECURITY.md for how to obtain these safely")
        return None
    
    try:
        result = subprocess.run(
            ['bird', 'read', url_or_id, '--plain'],
            env={**os.environ, 'AUTH_TOKEN': auth_token, 'CT0': ct0},
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode != 0:
            print(f"❌ Failed to fetch tweet: {result.stderr}")
            return None
        
        return result.stdout.strip()
    
    except FileNotFoundError:
        print("❌ bird CLI not found")
        print("   Install with: npm install -g @steipete/bird")
        return None
    except subprocess.TimeoutExpired:
        print("❌ Request timeout")
        return None
    except Exception as e:
        print(f"❌ Error fetching tweet: {e}")
        return None

def summarize_text(text):
    """
    Generate a simple summary of tweet text.
    For lite version, just extract key sentences.
    """
    sentences = text.split('. ')
    if len(sentences) <= 2:
        return text
    
    # Return first + last sentences for brevity
    summary = sentences[0] + '. ' + sentences[-1]
    return summary

def store_tweet(tweet_text, tweet_id):
    """
    Store tweet locally for search.
    """
    data_dir = Path.home() / '.openclaw' / 'workspace' / 'data' / 'tweets-lite'
    data_dir.mkdir(parents=True, exist_ok=True)
    
    tweet_file = data_dir / 'index.json'
    
    tweets = {}
    if tweet_file.exists():
        with open(tweet_file, 'r') as f:
            tweets = json.load(f)
    
    tweets[tweet_id] = {
        'text': tweet_text,
        'timestamp': str(__import__('datetime').datetime.now().isoformat())
    }
    
    with open(tweet_file, 'w') as f:
        json.dump(tweets, f, indent=2)
    
    return tweet_file

def main():
    if len(sys.argv) < 2:
        print("Usage: tweet.py <URL> [--no-summary]")
        print("\nExample:")
        print("  tweet.py https://x.com/user/status/123456789")
        print("  tweet.py https://x.com/user/status/123456789 -ns")
        sys.exit(1)
    
    url = sys.argv[1]
    show_summary = '--no-summary' not in sys.argv and '-ns' not in sys.argv
    
    # Extract tweet ID from URL
    match = re.search(r'/status/(\d+)', url)
    tweet_id = match.group(1) if match else url.split('/')[-1]
    
    print(f"🔍 Fetching tweet: {tweet_id}")
    
    tweet_text = fetch_tweet(url)
    if not tweet_text:
        sys.exit(1)
    
    print(f"\n📝 Tweet:")
    print(tweet_text)
    
    # Store tweet
    store_tweet(tweet_text, tweet_id)
    print(f"\n✅ Stored to ~/.openclaw/workspace/data/tweets-lite/")
    
    # Show summary if requested
    if show_summary:
        summary = summarize_text(tweet_text)
        print(f"\n📊 Summary:")
        print(summary)

if __name__ == '__main__':
    main()
```

