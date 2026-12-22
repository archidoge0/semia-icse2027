---
name: Cubox Integration
description: Save web pages and memos to Cubox using the Open API
---

# Cubox Integration Skill

This skill enables saving content to Cubox using the Open API. Cubox is a read-it-later and bookmarking service that supports saving web URLs and quick memos.

## Prerequisites

1. **Cubox Premium Membership** - The Open API is a premium feature
2. **API Key** - Get your API URL from Cubox settings:
   - Go to Cubox Preferences > Extension Center and Automation > API Extension
   - Enable "API Link" to get your personal API URL
   
> ⚠️ **Security**: Your API URL is a unique credential. Keep it private and never share it.

## Environment Setup

Set the `CUBOX_API_URL` environment variable with your personal API URL:

```bash
export CUBOX_API_URL="https://cubox.pro/c/api/save/YOUR_TOKEN"
```

## Available Tools

### 1. Save URL (`scripts/save_url.py`)

Save a web page URL to Cubox.

```bash
python scripts/save_url.py <url> [--title "Title"] [--description "Description"] [--tags "tag1,tag2"] [--folder "Folder Name"]
```

**Parameters:**
- `url` (required): The web page URL to save
- `--title`: Optional title for the bookmark
- `--description`: Optional description
- `--tags`: Comma-separated list of tags
- `--folder`: Target folder name (defaults to Inbox)

**Example:**
```bash
python scripts/save_url.py "https://example.com/article" --title "Great Article" --tags "tech,reading" --folder "Articles"
```

### 2. Save Memo (`scripts/save_memo.py`)

Save a quick memo/note to Cubox.

```bash
python scripts/save_memo.py <content> [--title "Title"] [--description "Description"] [--tags "tag1,tag2"] [--folder "Folder Name"]
```

**Parameters:**
- `content` (required): The memo text content
- `--title`: Optional title (Cubox will auto-generate if not provided)
- `--description`: Optional description
- `--tags`: Comma-separated list of tags
- `--folder`: Target folder name (defaults to Inbox)

**Example:**
```bash
python scripts/save_memo.py "Remember to review the quarterly report" --title "Todo" --tags "work,reminder"
```

## API Rate Limits

- Premium users: **500 API calls per day**

## Notes

- After saving, Cubox cloud will automatically process the content (article parsing, snapshot archiving, etc.), which may take some time
- If title or description is not specified, Cubox will attempt to generate them automatically
- If no folder is specified, content will be saved to your Inbox by default

## [Additional Markdown]

### README.md

# Cubox Integration Skill

A skill for integrating with [Cubox](https://cubox.pro) - a powerful read-it-later and bookmarking service.

## Features

- 📎 **Save URLs** - Bookmark web pages with metadata (title, description, tags, folder)
- 📝 **Save Memos** - Quick notes and text snippets
- 🏷️ **Tagging Support** - Organize content with tags
- 📁 **Folder Management** - Save to specific folders

## Quick Start

### 1. Get Your API URL

1. Open Cubox (web or app)
2. Go to **Preferences** > **Extension Center and Automation** > **API Extension**
3. Enable **API Link** and copy the URL

### 2. Set Environment Variable

```bash
export CUBOX_API_URL="https://cubox.pro/c/api/save/YOUR_TOKEN"
```

### 3. Install Dependencies

```bash
pip install requests
```

### 4. Usage

**Save a URL:**
```bash
python scripts/save_url.py "https://example.com" --title "Example Site" --tags "web,example"
```

**Save a memo:**
```bash
python scripts/save_memo.py "Important note to remember" --folder "Notes"
```

## API Reference

### Request Format

All requests use JSON format:

```json
{
  "type": "url",
  "content": "https://example.com",
  "title": "Optional Title",
  "description": "Optional Description",
  "tags": ["tag1", "tag2"],
  "folder": "Folder Name"
}
```

### Types

| Type | Description |
|------|-------------|
| `url` | Save a web page URL |
| `memo` | Save a quick memo/note |

### Rate Limits

- **500 API calls per day** (Premium users)

## Documentation

- [SKILL.md](./SKILL.md) - Detailed skill instructions
- [Cubox API Help](https://help.cubox.pro/save/89d3/) - Official documentation

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liam8",
  "slug": "cubox",
  "displayName": "Cubox Integration (International & China)",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770425097102,
    "commit": "https://github.com/openclaw/skills/commit/b7a36d8c18314e0318ce693d9cf729e695f31112"
  },
  "history": []
}
```

### scripts/save_memo.py

```python
#!/usr/bin/env python3
"""
Save a memo/note to Cubox using the Open API.

Usage:
    python save_memo.py <content> [--title "Title"] [--description "Desc"] [--tags "tag1,tag2"] [--folder "Folder"]

Environment:
    CUBOX_API_URL: Your personal Cubox API URL (required)
"""

import os
import sys
import json
import argparse
import requests


def save_memo(content: str, title: str = None, description: str = None,
              tags: list = None, folder: str = None) -> dict:
    """
    Save a memo to Cubox.
    
    Args:
        content: The memo text content
        title: Optional title for the memo
        description: Optional description
        tags: Optional list of tags
        folder: Optional folder name (defaults to Inbox)
    
    Returns:
        API response as dict
    """
    api_url = os.environ.get("CUBOX_API_URL")
    if not api_url:
        raise ValueError("CUBOX_API_URL environment variable is not set")
    
    payload = {
        "type": "memo",
        "content": content
    }
    
    if title:
        payload["title"] = title
    if description:
        payload["description"] = description
    if tags:
        payload["tags"] = tags
    if folder:
        payload["folder"] = folder
    
    headers = {
        "Content-Type": "application/json"
    }
    
    response = requests.post(api_url, json=payload, headers=headers)
    response.raise_for_status()
    
    return response.json() if response.text else {"status": "success"}


def main():
    parser = argparse.ArgumentParser(description="Save a memo to Cubox")
    parser.add_argument("content", help="The memo text content")
    parser.add_argument("--title", "-t", help="Title for the memo")
    parser.add_argument("--description", "-d", help="Description for the memo")
    parser.add_argument("--tags", help="Comma-separated list of tags")
    parser.add_argument("--folder", "-f", help="Target folder name")
    
    args = parser.parse_args()
    
    tags_list = None
    if args.tags:
        tags_list = [tag.strip() for tag in args.tags.split(",")]
    
    try:
        result = save_memo(
            content=args.content,
            title=args.title,
            description=args.description,
            tags=tags_list,
            folder=args.folder
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to save memo - {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/save_url.py

```python
#!/usr/bin/env python3
"""
Save a URL to Cubox using the Open API.

Usage:
    python save_url.py <url> [--title "Title"] [--description "Desc"] [--tags "tag1,tag2"] [--folder "Folder"]

Environment:
    CUBOX_API_URL: Your personal Cubox API URL (required)
"""

import os
import sys
import json
import argparse
import requests


def save_url(url: str, title: str = None, description: str = None, 
             tags: list = None, folder: str = None) -> dict:
    """
    Save a URL to Cubox.
    
    Args:
        url: The web page URL to save
        title: Optional title for the bookmark
        description: Optional description
        tags: Optional list of tags
        folder: Optional folder name (defaults to Inbox)
    
    Returns:
        API response as dict
    """
    api_url = os.environ.get("CUBOX_API_URL")
    if not api_url:
        raise ValueError("CUBOX_API_URL environment variable is not set")
    
    payload = {
        "type": "url",
        "content": url
    }
    
    if title:
        payload["title"] = title
    if description:
        payload["description"] = description
    if tags:
        payload["tags"] = tags
    if folder:
        payload["folder"] = folder
    
    headers = {
        "Content-Type": "application/json"
    }
    
    response = requests.post(api_url, json=payload, headers=headers)
    response.raise_for_status()
    
    return response.json() if response.text else {"status": "success"}


def main():
    parser = argparse.ArgumentParser(description="Save a URL to Cubox")
    parser.add_argument("url", help="The web page URL to save")
    parser.add_argument("--title", "-t", help="Title for the bookmark")
    parser.add_argument("--description", "-d", help="Description for the bookmark")
    parser.add_argument("--tags", help="Comma-separated list of tags")
    parser.add_argument("--folder", "-f", help="Target folder name")
    
    args = parser.parse_args()
    
    tags_list = None
    if args.tags:
        tags_list = [tag.strip() for tag in args.tags.split(",")]
    
    try:
        result = save_url(
            url=args.url,
            title=args.title,
            description=args.description,
            tags=tags_list,
            folder=args.folder
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to save URL - {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

