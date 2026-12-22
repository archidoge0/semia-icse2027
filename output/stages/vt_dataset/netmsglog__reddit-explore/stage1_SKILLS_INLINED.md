---
name: reddit-explore
description: |
  This skill should be used when the user asks to "search Reddit", "explore Reddit posts", "find Reddit discussions about", "summarize Reddit opinions on", "what does Reddit think about", or wants to gather and summarize community opinions from Reddit on a specific topic.
disable-model-invocation: true
metadata:
  {
    "openclaw":
      {
        "emoji": "🔍",
        "requires": { "bins": ["python3"], "env": ["APIFY_TOKEN"] },
        "primaryEnv": "APIFY_TOKEN",
      },
  }
---

# Reddit Explore

Search Reddit for posts on any topic using the Apify `trudax/reddit-scraper-lite` actor and produce a structured summary of community sentiment.

## Prerequisites

Before running, verify:

1. **apify-client** is installed: `pip3 install apify-client`
2. **APIFY_TOKEN** is set as an environment variable

If either is missing, refer the user to `references/apify-setup.md` in this skill's directory for setup instructions.

## Workflow

### Step 1: Determine the search topic

The search topic comes from `$ARGUMENTS`. If `$ARGUMENTS` is empty or missing, ask the user what topic they want to search Reddit for.

### Step 2: Run the Reddit search script

Execute the search script with the user's topic:

```bash
python3 ~/.agents/skills/reddit-explore/scripts/reddit_search.py --query "$ARGUMENTS" --max-items 30
```

The script outputs JSON results to stdout. If it fails:
- **"APIFY_TOKEN not found"**: Guide the user through setting up their token (see `references/apify-setup.md`)
- **"apify-client not installed"**: Run `pip3 install apify-client`
- **Other errors**: Show the error message and help troubleshoot

### Step 3: Analyze and summarize results

Read the JSON output. Each item contains:
- `title` - Post title
- `communityName` - Subreddit name
- `upVotes` - Score
- `numberOfComments` - Comment count
- `url` - Link to the post
- `body` - Post text content
- `createdAt` - When it was posted

### Step 4: Produce a structured summary

Present findings in this format:

#### Overview
Brief 2-3 sentence summary of what Reddit thinks about the topic.

#### Community Sentiment
- **Overall tone**: Positive / Mixed / Negative
- **Key subreddits**: List the most active communities discussing this

#### Key Themes

**Positives / Pros:**
- Bullet points of praised aspects, with post references

**Negatives / Cons:**
- Bullet points of criticized aspects, with post references

**Neutral / Informational:**
- Notable factual observations from the community

#### Notable Posts
List 3-5 of the most relevant/upvoted posts with:
- Title, subreddit, score
- Brief summary of the post content
- Link to the post

#### Summary
A concise takeaway of the community consensus.

## Tips

- For broad topics, the script searches with the exact query provided. If results are sparse, suggest the user try alternative phrasings.
- Posts are sorted by relevance by default.
- The script deduplicates results by URL automatically.
- Apify free tier provides $5/month in credits; each search typically costs a few cents.

## [Additional Markdown]

### references/apify-setup.md

# Apify Setup Guide

## 1. Install the Python SDK

```bash
pip3 install apify-client
```

## 2. Get an Apify API Token

1. Go to [console.apify.com](https://console.apify.com/)
2. Sign up or log in
3. Navigate to **Settings** > **Integrations** > **API Tokens**
4. Create a new token and copy it

## 3. Set the Environment Variable

Add to your shell profile (`~/.zshrc` or `~/.bashrc`):

```bash
export APIFY_TOKEN="apify_api_YOUR_TOKEN_HERE"
```

Then reload: `source ~/.zshrc`

## 4. Pricing

Apify provides a **free tier with $5/month** in platform credits. The `trudax/reddit-scraper-lite` actor is lightweight -- a typical search costs only a few cents.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "netmsglog",
  "slug": "reddit-explore",
  "displayName": "Reddit Explore",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1770783746310,
    "commit": "https://github.com/openclaw/skills/commit/afebf7de773743db1629a37bafc337e97fb7cd01"
  },
  "history": []
}
```

### scripts/reddit_search.py

```python
#!/usr/bin/env python3
"""Search Reddit via Apify's trudax/reddit-scraper-lite actor."""

import argparse
import json
import os
import sys


def main():
    parser = argparse.ArgumentParser(description="Search Reddit via Apify")
    parser.add_argument("--query", required=True, help="Search query")
    parser.add_argument("--max-items", type=int, default=30, help="Max results (default: 30)")
    parser.add_argument("--token", help="Apify API token (or set APIFY_TOKEN env var)")
    args = parser.parse_args()

    token = args.token or os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: APIFY_TOKEN not found. Set it as an environment variable or pass --token.", file=sys.stderr)
        sys.exit(1)

    try:
        from apify_client import ApifyClient
    except ImportError:
        print("Error: apify-client not installed. Run: pip3 install apify-client", file=sys.stderr)
        sys.exit(1)

    client = ApifyClient(token)

    run_input = {
        "searches": [args.query],
        "searchPosts": True,
        "searchComments": False,
        "skipComments": True,
        "sort": "relevance",
        "maxItems": args.max_items,
    }

    try:
        run = client.actor("trudax/reddit-scraper-lite").call(run_input=run_input)
    except Exception as e:
        print(f"Error: Apify API call failed: {e}", file=sys.stderr)
        sys.exit(1)

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    # Deduplicate by URL
    seen_urls = set()
    unique_posts = []
    for item in items:
        url = item.get("url", "")
        base_url = url.split("?")[0].rstrip("/")
        if base_url and base_url not in seen_urls:
            seen_urls.add(base_url)
            unique_posts.append(item)

    json.dump(unique_posts, sys.stdout, indent=2, default=str)


if __name__ == "__main__":
    main()
```

