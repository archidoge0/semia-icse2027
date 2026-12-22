---
name: miniflux
description: Manage Miniflux - Modern minimalist feed reader via REST API. Use for listing feeds and entries, creating/removing subscriptions, searching articles, managing categories, and marking entries as read/unread.
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["python3"], "env": ["MINIFLUX_URL", "MINIFLUX_TOKEN"] },
        "primaryEnv": "MINIFLUX_TOKEN"
      }
  }
---

# Miniflux Skill

Manage Miniflux - Modern minimalist feed reader via REST API.

Use for listing feeds and entries, creating/removing subscriptions, searching articles, managing categories, and marking entries as read/unread.

## Setup

This skill requires Python and the Miniflux Python client.

```bash
# Install the miniflux Python package
uv pip install miniflux
```

## Configuration

Set the following environment variables:

```bash
export MINIFLUX_URL="https://your-miniflux-instance.com"
export MINIFLUX_TOKEN="your-api-token-here"
```

To get an API token:
1. Log in to your Miniflux instance
2. Go to Settings > API Keys
3. Click "Create a new API key"
4. Copy the token and set it in MINIFLUX_TOKEN

## Usage

### CLI Wrapper

```bash
# List all feeds
bash miniflux.sh feeds

# List categories
bash miniflux.sh categories

# Get unread entries
bash miniflux.sh entries --status unread

# Search entries
bash miniflux.sh entries --search "kubernetes"

# Create a new feed
bash miniflux.sh create-feed --url "https://example.com/feed.xml" --category 1

# Refresh all feeds
bash miniflux.sh refresh-all

# Mark entries as read
bash miniflux.sh mark-read --entry-ids 123,456

# Mark feed as read
bash miniflux.sh mark-feed-read --feed-id 42

# Toggle bookmark/star
bash miniflux.sh toggle-bookmark --entry-id 123

# Discover subscriptions from a website
bash miniflux.sh discover --url "https://example.org"

# Delete a feed
bash miniflux.sh delete-feed --feed-id 42

# Get feed details
bash miniflux.sh feed --feed-id 42

# Get counters (unread/read)
bash miniflux.sh counters

# Get current user info
bash miniflux.sh me

# Get specific entry
bash miniflux.sh entry --entry-id 123

# Create category
bash miniflux.sh create-category --title "Tech News"

# Delete category
bash miniflux.sh delete-category --category-id 5

# Update feed
bash miniflux.sh update-feed --feed-id 42 --title "New Title" --category-id 3
```

## Commands Reference

| Command | Description |
|---------|-------------|
| `feeds` | List all feeds |
| `categories` | List all categories |
| `entries` | List entries with filters (status, search, limit, etc.) |
| `entry` | Get a specific entry by ID |
| `create-feed` | Create a new feed subscription |
| `update-feed` | Update an existing feed |
| `delete-feed` | Delete a feed |
| `refresh-all` | Refresh all feeds |
| `refresh-feed` | Refresh a specific feed |
| `mark-read` | Mark specific entries as read |
| `mark-unread` | Mark specific entries as unread |
| `mark-feed-read` | Mark all entries of a feed as read |
| `toggle-bookmark` | Toggle bookmark/star status of an entry |
| `discover` | Discover subscriptions from a URL |
| `counters` | Get unread/read counters per feed |
| `me` | Get current user info |
| `create-category` | Create a new category |
| `delete-category` | Delete a category |

## Filters for Entries

When using the `entries` command, you can filter by:

- `--status`: Entry status (unread, read, or removed)
- `--limit`: Number of entries to return (default: 100)
- `--offset`: Number of entries to skip
- `--direction`: Sort direction (asc or desc)
- `--search`: Search query string
- `--category-id`: Filter by category ID
- `--feed-id`: Filter by feed ID
- `--starred`: Filter starred entries (true/false)
- `--before`: Unix timestamp for entries before this time
- `--after`: Unix timestamp for entries after this time

## Examples

```bash
# Get last 10 unread entries
bash miniflux.sh entries --status unread --limit 10

# Search for Kubernetes articles
bash miniflux.sh entries --search "kubernetes" --limit 20

# Get entries from a specific feed
bash miniflux.sh entries --feed-id 42 --limit 15

# Get starred entries
bash miniflux.sh entries --starred true

# Create a feed with crawler enabled
bash miniflux.sh create-feed --url "https://techcrunch.com/feed/" --category 1 --crawler true

# Discover feeds from a blog
bash miniflux.sh discover --url "https://example.com"
```

## API Endpoints Supported

- `/v1/feeds` - List feeds
- `/v1/feeds/{id}` - Get feed details
- `/v1/feeds/{id}/entries` - Get feed entries
- `/v1/feeds/{id}/refresh` - Refresh feed
- `/v1/feeds/{id}/mark-all-as-read` - Mark feed entries as read
- `/v1/categories` - List categories
- `/v1/categories/{id}/entries` - Get category entries
- `/v1/entries` - List entries
- `/v1/entries/{id}` - Get entry
- `/v1/entries/{id}/bookmark` - Toggle bookmark
- `/v1/feeds/refresh` - Refresh all feeds
- `/v1/discover` - Discover subscriptions
- `/v1/feeds/counters` - Get counters
- `/v1/me` - Current user info

## Error Handling

The script will exit with error code 1 on API errors and display the error message from Miniflux.

## Dependencies

- Python 3.8+
- Miniflux Python client (`uv pip install miniflux`)

## Documentation

Full API documentation: https://miniflux.app/docs/api.html

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the Miniflux skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.3](https://github.com/dorogoy/miniflux-skill/compare/v0.2.2...v0.2.3) (2026-02-16)


### Bug Fixes

* add required environment variables to registry metadata ([23ed5fe](https://github.com/dorogoy/miniflux-skill/commit/23ed5fed61c39007d4cff8e41f9df83daada722d))

## [0.2.2](https://github.com/dorogoy/miniflux-skill/compare/v0.2.1...v0.2.2) (2026-02-16)


### Bug Fixes

* remove hardcoded MINIFLUX_URL and auto-install ([6f04c53](https://github.com/dorogoy/miniflux-skill/commit/6f04c53befee7ebcf6ee32333627b92d430ceac1))

## [0.2.1](https://github.com/dorogoy/miniflux-skill/compare/v0.2.0...v0.2.1) (2026-02-15)


### Bug Fixes

* add release-please-manifest.json to .clawhubignore ([5589053](https://github.com/dorogoy/miniflux-skill/commit/5589053477144eea436d5c2d2bd10098dabc04d8))

## [0.2.0](https://github.com/dorogoy/miniflux-skill/compare/v0.1.0...v0.2.0) (2026-02-15)


### Features

* add toggle-bookmark command ([bc529e4](https://github.com/dorogoy/miniflux-skill/commit/bc529e4d49aa02a26d5f5cc1c7158805db86efb5))


### Bug Fixes

* add .clawhubignore to exclude release-please-config.json and tests/ from clawhub package ([d694a16](https://github.com/dorogoy/miniflux-skill/commit/d694a16be5fab6141077e52170fd87f571f664ee))
* ensure release-please-action has proper permissions ([d45ad5f](https://github.com/dorogoy/miniflux-skill/commit/d45ad5f3dfdce1f0a31ff0e7d5b6409c447e426a))

## [Unreleased]

## [0.1.0] - 2026-02-14

### Added
- Initial skill implementation
- REST API v1 integration with X-Auth-Token authentication
- Full feed management (list, create, update, delete, refresh)
- Categories management
- Entries with advanced filters (status, search, limit, etc.)
- Counter support for unread/read tracking
- Discovery from URLs
- Python client integration with official `miniflux` package
- Comprehensive documentation (SKILL.md and README.md)
- GitHub Actions workflows for testing and releases
- Initial `.gitignore` for Python projects

### CONTRIBUTING.md

# Contributing to Miniflux Skill

Thank you for your interest in contributing to the Miniflux skill for OpenClaw!

## Development Workflow

### For Public Repository

All changes to this repository must go through **Pull Requests**. This ensures code quality and proper versioning.

## Semantic Releases

This project uses [semantic releases](https://www.conventionalcommits.org/) and [release-please-action](https://github.com/googleapis/release-please-action) for automated versioning.

### Commit Message Format

Your commit messages must follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

#### Types:

- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only changes
- `style`: Changes that do not affect the meaning of the code
- `refactor`: A code change that neither fixes a bug nor adds a feature
- `perf`: A code change that improves performance
- `test`: Adding missing tests or correcting existing tests
- `chore`: Changes to the build process or auxiliary tools
- `ci`: Changes to CI configuration files and scripts

#### Examples:

```bash
feat(feeds): add support for OPML import/export
fix(auth): handle missing MINIFLUX_TOKEN gracefully
docs(readme): update installation instructions
test: add tests for feed creation endpoint
```

### Release Process

1. Developer creates a PR with conventional commits
2. CI/CD runs tests
3. PR is merged to `master` branch
4. `release.yaml` workflow runs automatically
5. Release is created with version based on commit types
6. CHANGELOG.md is automatically updated
7. Skill is published to ClawHub (if configured)

#### Version Bumps:

- `feat:` → Minor version bump (0.1.0 → 0.2.0)
- `fix:` → Patch version bump (0.1.0 → 0.1.1)
- `feat!` or `fix!:**` or `BREAKING CHANGE:` → Major version bump (0.1.0 → 1.0.0)

## Testing

Before creating a PR, run tests locally:

```bash
# Install dependencies
make install

# Run tests
make test

# Run all checks
make check
```

## Pull Request Process

1. Fork the repository
2. Create a new branch: `git checkout -b feat/my-new-feature`
3. Make your changes with conventional commits
4. Run tests: `make check`
5. Commit your changes
6. Push to your fork
7. Create a Pull Request to `master` branch

## Code Style

- All documentation must be in English
- Keep SKILL.md and README.md updated
- Add tests for new features
- Update CHANGELOG.md for unreleased changes manually if needed

## Questions?

Open an issue or discussion for questions or suggestions!

### README.md

# Miniflux Skill for OpenClaw

Manage Miniflux - Modern minimalist feed reader via REST API.

## Overview

This skill provides a CLI interface to Miniflux, allowing you to:
- List feeds and entries
- Create/remove/update subscriptions
- Search and read articles
- Manage categories
- Mark entries as read/unread
- Discover new subscriptions

## Installation

1. Install the Python Miniflux client:

```bash
python3 -m pip install --user --break-system-packages miniflux
```

Or using uv (recommended):

```bash
uv pip install --system miniflux
```

2. Set up environment variables:

```bash
export MINIFLUX_URL="https://reader.etereo.cloud"
export MINIFLUX_TOKEN="your-api-token-here"
```

To get an API token:
- Log in to your Miniflux instance
- Go to Settings > API Keys
- Click "Create a new API key"
- Copy the token

## Usage

### Basic Commands

```bash
# List all feeds
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh feeds

# List categories
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh categories

# Get unread entries (last 10)
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entries --status unread --limit 10

# Search for articles
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entries --search "kubernetes"

# Get current user info
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh me

# Get counters
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh counters
```

### Feed Management

```bash
# Create a new feed
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh create-feed --url "https://example.com/feed.xml" --category 1

# Update a feed
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh update-feed --feed-id 42 --title "New Title" --category 3

# Delete a feed
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh delete-feed --feed-id 42

# Refresh all feeds
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh refresh-all

# Refresh a specific feed
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh refresh-feed --feed-id 42
```

### Entry Management

```bash
# Get specific entry
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entry --entry-id 123

# Mark entries as read
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh mark-read --entry-ids "123,456,789"

# Mark entries as unread
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh mark-unread --entry-ids "123,456"

# Mark all entries in a feed as read
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh mark-feed-read --feed-id 42
```

### Category Management

```bash
# Create a new category
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh create-category --title "Tech News"

# Delete a category
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh delete-category --category-id 5
```

### Discovery

```bash
# Discover feeds from a website
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh discover --url "https://example.org"
```

## Advanced Filters

For the `entries` command, you can use these filters:

- `--status`: Entry status (unread, read, or removed)
- `--limit`: Number of entries to return (default: 100)
- `--offset`: Number of entries to skip
- `--direction`: Sort direction (asc or desc)
- `--search`: Search query string
- `--category-id`: Filter by category ID
- `--feed-id`: Filter by feed ID
- `--starred`: Filter starred entries (true/false)
- `--before`: Unix timestamp for entries before this time
- `--after`: Unix timestamp for entries after this time
- `--full-content`: Show full content (default: summary)

## Examples

```bash
# Get last 20 unread entries from a specific category
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entries --status unread --category-id 2 --limit 20

# Search for Kubernetes articles published recently
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entries --search "kubernetes" --status unread --limit 10

# Get starred entries with full content
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh entries --starred true --full-content

# Create a feed with crawler enabled
bash /home/moltbot/clawd/skills/miniflux/scripts/miniflux.sh create-feed --url "https://techcrunch.com/feed/" --category 1 --crawler
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MINIFLUX_URL` | Miniflux base URL | https://reader.etereo.cloud |
| `MINIFLUX_TOKEN` | API authentication token | Required |

## API Reference

Full API documentation: https://miniflux.app/docs/api.html

## Troubleshooting

### Error: miniflux package not installed

```bash
python3 -m pip install --user --break-system-packages miniflux
```

### Error: MINIFLUX_TOKEN not set

Make sure to set the environment variable:

```bash
export MINIFLUX_TOKEN="your-token-here"
```

### API returns 404

Make sure the MINIFLUX_URL is set correctly (without `/v1/` at the end):

```bash
export MINIFLUX_URL="https://reader.etereo.cloud"  # Correct
export MINIFLUX_URL="https://reader.etereo.cloud/v1/"  # Wrong
```

## License

This skill is part of OpenClaw and follows the same license.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

### Semantic Releases

This project uses [semantic releases](https://www.conventionalcommits.org/) with [release-please-action](https://github.com/googleapis/release-please-action).

#### Commit Format

```
<type>(<scope>): <subject>
```

Types:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `test:` Tests
- `chore:` Build/auxiliary changes

Example:
```bash
git commit -m "feat(feeds): add OPML import support"
git commit -m "fix(auth): handle missing MINIFLUX_TOKEN gracefully"
```

#### Release Process

1. Create PR with conventional commits
2. CI runs tests
3. Merge to `master` triggers release workflow
4. Automatic version bump based on commit types
5. CHANGELOG.md updated automatically
6. Published to ClawHub

## Tests

```bash
# Install dependencies
make install

# Run tests
make test

# Run all checks
make check
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorogoy",
  "slug": "miniflux-skill",
  "displayName": "Miniflux Skill",
  "latest": {
    "version": "0.2.3",
    "publishedAt": 1771248997254,
    "commit": "https://github.com/openclaw/skills/commit/615bdb69241bac3c8c008e186f27d8b29145d789"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771141265298,
      "commit": "https://github.com/openclaw/skills/commit/ff0d03862c8a9de0342f94c5ff54f502add33097"
    }
  ]
}
```

### scripts/miniflux-cli.py

```python
#!/usr/bin/env python3
# Miniflux API Client
# Modern minimalist feed reader management

import sys
import json
import os
import argparse
from datetime import datetime
from urllib.parse import urlencode

try:
    import miniflux
except ImportError:
    print("Error: miniflux package not installed.", file=sys.stderr)
    print("Install with: uv pip install miniflux", file=sys.stderr)
    sys.exit(1)


def get_client():
    """Create and return a Miniflux client instance."""
    url = os.environ.get('MINIFLUX_URL')
    token = os.environ.get('MINIFLUX_TOKEN')

    if not url or not token:
        print("Error: MINIFLUX_URL and MINIFLUX_TOKEN environment variables must be set.", file=sys.stderr)
        sys.exit(1)

    return miniflux.Client(url, api_key=token)


def format_entry(entry, full_content=False):
    """Format an entry for display."""
    status_icon = "📖" if entry.get('status') == 'unread' else "✅"
    star_icon = "⭐" if entry.get('starred') else ""

    output = f"\n{status_icon} {entry.get('title', 'No title')}"
    if star_icon:
        output += f" {star_icon}"

    output += f"\n   URL: {entry.get('url', 'N/A')}"

    if entry.get('feed'):
        feed_title = entry.get('feed', {}).get('title', 'Unknown feed')
        output += f"\n   Feed: {feed_title}"

    if entry.get('published_at'):
        pub_date = datetime.fromisoformat(entry['published_at'].replace('Z', '+00:00'))
        output += f"\n   Published: {pub_date.strftime('%Y-%m-%d %H:%M')}"

    if entry.get('reading_time'):
        output += f"\n   Reading time: {entry.get('reading_time')} min"

    if full_content and entry.get('content'):
        # Strip HTML tags for cleaner output
        import re
        content = re.sub(r'<[^>]+>', '', entry['content'])
        content = re.sub(r'\s+', ' ', content).strip()
        if len(content) > 500:
            content = content[:500] + "..."
        output += f"\n   Content: {content}"

    output += f"\n   ID: {entry.get('id')}"

    return output


def cmd_feeds(args):
    """List all feeds."""
    client = get_client()
    feeds = client.get_feeds()

    print(f"\n📰 {len(feeds)} feeds found:\n")

    for feed in feeds:
        print(f"  [{feed['id']}] {feed['title']}")
        print(f"      URL: {feed['site_url']}")
        if feed.get('category'):
            print(f"      Category: {feed['category']['title']} (ID: {feed['category']['id']})")
        if feed.get('parsing_error_message'):
            print(f"      ⚠️  Error: {feed['parsing_error_message']}")
        print()

    return 0


def cmd_categories(args):
    """List all categories."""
    client = get_client()
    categories = client.get_categories()

    print(f"\n📁 {len(categories)} categories:\n")

    for cat in categories:
        print(f"  [{cat['id']}] {cat['title']}")
        if 'feed_count' in cat:
            print(f"      Feeds: {cat['feed_count']}")
        if 'total_unread' in cat:
            print(f"      Unread: {cat['total_unread']}")
        print()

    return 0


def cmd_entries(args):
    """List entries with filters."""
    client = get_client()

    # Build filters
    filters = {}
    if args.status:
        filters['status'] = args.status
    if args.limit:
        filters['limit'] = args.limit
    if args.offset:
        filters['offset'] = args.offset
    if args.direction:
        filters['direction'] = args.direction
    if args.search:
        filters['search'] = args.search
    if args.starred is not None:
        filters['starred'] = args.starred
    if args.before:
        filters['before'] = args.before
    if args.after:
        filters['after'] = args.after

    # Get entries
    if args.feed_id:
        result = client.get_feed_entries(args.feed_id, **filters)
    elif args.category_id:
        result = client.get_category_entries(args.category_id, **filters)
    else:
        result = client.get_entries(**filters)

    total = result.get('total', 0)
    entries = result.get('entries', [])

    print(f"\n📚 {total} entries found (showing {len(entries)})\n")

    for entry in entries:
        print(format_entry(entry, full_content=args.full_content))

    return 0


def cmd_entry(args):
    """Get a specific entry."""
    client = get_client()
    entry = client.get_entry(args.entry_id)

    print(format_entry(entry, full_content=True))

    if entry.get('content'):
        print(f"\n📝 Full Content:\n{entry['content']}")

    return 0


def cmd_create_feed(args):
    """Create a new feed."""
    client = get_client()

    feed_data = {
        'feed_url': args.url
    }

    if args.category:
        feed_data['category_id'] = args.category
    if args.crawler:
        feed_data['crawler'] = True
    if args.user_agent:
        feed_data['user_agent'] = args.user_agent

    feed_id = client.create_feed(**feed_data)
    print(f"\n✅ Feed created successfully! Feed ID: {feed_id}")

    return 0


def cmd_update_feed(args):
    """Update an existing feed."""
    client = get_client()

    update_data = {}
    if args.title:
        update_data['title'] = args.title
    if args.category:
        update_data['category_id'] = args.category
    if args.url:
        update_data['feed_url'] = args.url
    if args.site_url:
        update_data['site_url'] = args.site_url
    if args.crawler is not None:
        update_data['crawler'] = args.crawler
    if args.user_agent:
        update_data['user_agent'] = args.user_agent

    if not update_data:
        print("Error: No update fields provided.", file=sys.stderr)
        return 1

    client.update_feed(args.feed_id, **update_data)
    print(f"\n✅ Feed {args.feed_id} updated successfully!")

    return 0


def cmd_delete_feed(args):
    """Delete a feed."""
    client = get_client()
    client.delete_feed(args.feed_id)
    print(f"\n✅ Feed {args.feed_id} deleted successfully!")

    return 0


def cmd_refresh_all(args):
    """Refresh all feeds."""
    client = get_client()
    client.refresh_feeds()
    print("\n✅ All feeds refresh started (runs in background)")

    return 0


def cmd_refresh_feed(args):
    """Refresh a specific feed."""
    client = get_client()
    client.refresh_feed(args.feed_id)
    print(f"\n✅ Feed {args.feed_id} refresh started")

    return 0


def cmd_mark_read(args):
    """Mark entries as read."""
    client = get_client()

    entry_ids = [int(eid) for eid in args.entry_ids.split(',')]
    client.update_entries(entry_ids, status='read')

    print(f"\n✅ Marked {len(entry_ids)} entries as read")

    return 0


def cmd_mark_unread(args):
    """Mark entries as unread."""
    client = get_client()

    entry_ids = [int(eid) for eid in args.entry_ids.split(',')]
    client.update_entries(entry_ids, status='unread')

    print(f"\n✅ Marked {len(entry_ids)} entries as unread")

    return 0


def cmd_mark_feed_read(args):
    """Mark all entries of a feed as read."""
    client = get_client()

    # Miniflux doesn't have a direct method for this in the Python client
    # We need to get all entries and mark them as read
    result = client.get_feed_entries(args.feed_id, status='unread')
    entry_ids = [e['id'] for e in result.get('entries', [])]

    if entry_ids:
        client.update_entries(entry_ids, status='read')
        print(f"\n✅ Marked {len(entry_ids)} entries as read in feed {args.feed_id}")
    else:
        print(f"\n✅ No unread entries in feed {args.feed_id}")

    return 0


def cmd_discover(args):
    """Discover subscriptions from a URL."""
    client = get_client()
    subscriptions = client.discover(args.url)

    print(f"\n🔍 Discovered {len(subscriptions)} feed(s) from {args.url}:\n")

    for sub in subscriptions:
        print(f"  Type: {sub.get('type', 'unknown')}")
        print(f"  Title: {sub.get('title', 'N/A')}")
        print(f"  URL: {sub.get('url', 'N/A')}")
        print()

    return 0


def cmd_counters(args):
    """Get unread/read counters per feed."""
    client = get_client()
    feeds = client.get_feeds()
    counters = client.get_feed_counters()

    reads = counters.get('reads', {})
    unreads = counters.get('unreads', {})

    print(f"\n📊 Feed counters:\n")

    total_unread = 0
    total_read = 0

    for feed in feeds:
        feed_id = str(feed['id'])
        unread_count = unreads.get(feed_id, 0)
        read_count = reads.get(feed_id, 0)

        print(f"  [{feed['id']}] {feed['title']}")
        print(f"      📖 Unread: {unread_count}")
        print(f"      ✅ Read: {read_count}")
        print()

        total_unread += unread_count
        total_read += read_count

    print(f"  Total: 📖 {total_unread} unread, ✅ {total_read} read\n")

    return 0


def cmd_me(args):
    """Get current user info."""
    client = get_client()
    user = client.me()

    print(f"\n👤 Current User Info:\n")
    print(f"  Username: {user.get('username', 'N/A')}")
    print(f"  ID: {user.get('id', 'N/A')}")
    print(f"  Admin: {user.get('is_admin', False)}")
    print(f"  Theme: {user.get('theme', 'N/A')}")
    print(f"  Language: {user.get('language', 'N/A')}")
    print(f"  Timezone: {user.get('timezone', 'N/A')}")
    print(f"  Entries per page: {user.get('entries_per_page', 'N/A')}")
    print(f"  Last login: {user.get('last_login_at', 'Never')}\n")

    return 0


def cmd_create_category(args):
    """Create a new category."""
    client = get_client()
    category = client.create_category(args.title)

    print(f"\n✅ Category created! ID: {category['id']}, Title: {category['title']}\n")

    return 0


def cmd_toggle_bookmark(args):
    """Toggle bookmark/star status of an entry."""
    client = get_client()
    is_starred = client.toggle_bookmark(args.entry_id)

    status = "⭐ starred" if is_starred else "○ unstarred"
    print(f"\n✅ Entry {args.entry_id} {status}\n")

    return 0


def cmd_delete_category(args):
    """Delete a category."""
    client = get_client()
    client.delete_category(args.category_id)

    print(f"\n✅ Category {args.category_id} deleted successfully!\n")

    return 0


def main():
    parser = argparse.ArgumentParser(description='Miniflux CLI - Feed Reader Management')
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Feeds
    subparsers.add_parser('feeds', help='List all feeds').set_defaults(func=cmd_feeds)

    # Categories
    subparsers.add_parser('categories', help='List all categories').set_defaults(func=cmd_categories)

    # Entries
    entries_parser = subparsers.add_parser('entries', help='List entries with filters')
    entries_parser.add_argument('--status', choices=['unread', 'read', 'removed'], help='Filter by status')
    entries_parser.add_argument('--limit', type=int, default=100, help='Number of entries to return')
    entries_parser.add_argument('--offset', type=int, help='Number of entries to skip')
    entries_parser.add_argument('--direction', choices=['asc', 'desc'], help='Sort direction')
    entries_parser.add_argument('--search', help='Search query')
    entries_parser.add_argument('--category-id', type=int, help='Filter by category ID')
    entries_parser.add_argument('--feed-id', type=int, help='Filter by feed ID')
    entries_parser.add_argument('--starred', type=bool, help='Filter starred entries')
    entries_parser.add_argument('--before', type=int, help='Entries before Unix timestamp')
    entries_parser.add_argument('--after', type=int, help='Entries after Unix timestamp')
    entries_parser.add_argument('--full-content', action='store_true', help='Show full content')
    entries_parser.set_defaults(func=cmd_entries)

    # Entry
    entry_parser = subparsers.add_parser('entry', help='Get a specific entry')
    entry_parser.add_argument('--entry-id', type=int, required=True, help='Entry ID')
    entry_parser.set_defaults(func=cmd_entry)

    # Create feed
    create_feed_parser = subparsers.add_parser('create-feed', help='Create a new feed')
    create_feed_parser.add_argument('--url', required=True, help='Feed URL')
    create_feed_parser.add_argument('--category', type=int, help='Category ID')
    create_feed_parser.add_argument('--crawler', action='store_true', help='Enable crawler')
    create_feed_parser.add_argument('--user-agent', help='Custom user agent')
    create_feed_parser.set_defaults(func=cmd_create_feed)

    # Update feed
    update_feed_parser = subparsers.add_parser('update-feed', help='Update a feed')
    update_feed_parser.add_argument('--feed-id', type=int, required=True, help='Feed ID')
    update_feed_parser.add_argument('--title', help='New title')
    update_feed_parser.add_argument('--category', type=int, help='New category ID')
    update_feed_parser.add_argument('--url', help='New feed URL')
    update_feed_parser.add_argument('--site-url', help='New site URL')
    update_feed_parser.add_argument('--crawler', action='store_true', help='Enable crawler')
    update_feed_parser.add_argument('--no-crawler', dest='crawler', action='store_false', help='Disable crawler')
    update_feed_parser.add_argument('--user-agent', help='Custom user agent')
    update_feed_parser.set_defaults(func=cmd_update_feed)

    # Delete feed
    delete_feed_parser = subparsers.add_parser('delete-feed', help='Delete a feed')
    delete_feed_parser.add_argument('--feed-id', type=int, required=True, help='Feed ID')
    delete_feed_parser.set_defaults(func=cmd_delete_feed)

    # Refresh all
    subparsers.add_parser('refresh-all', help='Refresh all feeds').set_defaults(func=cmd_refresh_all)

    # Refresh feed
    refresh_feed_parser = subparsers.add_parser('refresh-feed', help='Refresh a specific feed')
    refresh_feed_parser.add_argument('--feed-id', type=int, required=True, help='Feed ID')
    refresh_feed_parser.set_defaults(func=cmd_refresh_feed)

    # Mark read
    mark_read_parser = subparsers.add_parser('mark-read', help='Mark entries as read')
    mark_read_parser.add_argument('--entry-ids', required=True, help='Comma-separated entry IDs')
    mark_read_parser.set_defaults(func=cmd_mark_read)

    # Mark unread
    mark_unread_parser = subparsers.add_parser('mark-unread', help='Mark entries as unread')
    mark_unread_parser.add_argument('--entry-ids', required=True, help='Comma-separated entry IDs')
    mark_unread_parser.set_defaults(func=cmd_mark_unread)

    # Mark feed read
    mark_feed_read_parser = subparsers.add_parser('mark-feed-read', help='Mark all entries of a feed as read')
    mark_feed_read_parser.add_argument('--feed-id', type=int, required=True, help='Feed ID')
    mark_feed_read_parser.set_defaults(func=cmd_mark_feed_read)

    # Discover
    discover_parser = subparsers.add_parser('discover', help='Discover subscriptions from a URL')
    discover_parser.add_argument('--url', required=True, help='URL to discover feeds from')
    discover_parser.set_defaults(func=cmd_discover)

    # Counters
    subparsers.add_parser('counters', help='Get unread/read counters per feed').set_defaults(func=cmd_counters)

    # Me
    subparsers.add_parser('me', help='Get current user info').set_defaults(func=cmd_me)

    # Create category
    create_category_parser = subparsers.add_parser('create-category', help='Create a new category')
    create_category_parser.add_argument('--title', required=True, help='Category title')
    create_category_parser.set_defaults(func=cmd_create_category)

    # Toggle bookmark
    toggle_bookmark_parser = subparsers.add_parser('toggle-bookmark', help='Toggle bookmark/star status of an entry')
    toggle_bookmark_parser.add_argument('--entry-id', type=int, required=True, help='Entry ID')
    toggle_bookmark_parser.set_defaults(func=cmd_toggle_bookmark)

    # Delete category
    delete_category_parser = subparsers.add_parser('delete-category', help='Delete a category')
    delete_category_parser.add_argument('--category-id', type=int, required=True, help='Category ID')
    delete_category_parser.set_defaults(func=cmd_delete_category)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
```

### scripts/miniflux.sh

```shell
#!/bin/bash
# Miniflux CLI Wrapper
# Manage Miniflux - Modern minimalist feed reader

# Check required environment variables
if [ -z "$MINIFLUX_URL" ]; then
    echo "Error: MINIFLUX_URL environment variable must be set."
    echo "Example: export MINIFLUX_URL=\"https://your-miniflux-instance.com\""
    exit 1
fi

if [ -z "$MINIFLUX_TOKEN" ]; then
    echo "Error: MINIFLUX_TOKEN environment variable must be set."
    echo "Get your token from Settings > API Keys in Miniflux UI"
    exit 1
fi

# Export variables for Python script
export MINIFLUX_URL
export MINIFLUX_TOKEN

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check if miniflux package is installed
if ! python3 -c "import miniflux" 2>/dev/null; then
    echo "Error: miniflux Python package not installed."
    echo "Please install it manually:"
    echo "  uv pip install miniflux"
    echo ""
    echo "Or with pip:"
    echo "  pip install miniflux"
    exit 1
fi

# Run Python script
python3 "$SCRIPT_DIR/miniflux-cli.py" "$@"
```

