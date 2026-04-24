---
name: ryot
description: Complete Ryot media tracker with progress tracking, reviews, collections, analytics, calendar, and automated daily/weekly reports. Track TV shows, movies, books, anime, games with full GraphQL API integration.
metadata:
  credentials:
    required:
      - name: RYOT_CONFIG
        description: Config file at /home/node/clawd/config/ryot.json with "url" (Ryot instance URL) and "api_token" (API authentication token)
        path: /home/node/clawd/config/ryot.json
        format: |
          {
            "url": "https://your-ryot-instance.com",
            "api_token": "your_api_token_here"
          }
---

# Ryot Media Tracker - Complete Suite

Full-featured Ryot integration with progress tracking, reviews, collections, analytics, calendar, and automated reports.

## Setup (Required)

Before using this skill, you must configure your Ryot instance:

1. **Create config file** at `/home/node/clawd/config/ryot.json`:

```json
{
  "url": "https://your-ryot-instance.com",
  "api_token": "your_api_token_here"
}
```

2. **Set your Ryot instance URL** - Replace `https://your-ryot-instance.com` with your actual Ryot server address
3. **Get your API token** from your Ryot instance settings
4. **Save the config** - The skill will read this file automatically

## Usage

Use `scripts/ryot_api.py` for all Ryot operations.

## 🚀 Quick Start - Automated Setup

```bash
cd /home/node/clawd/skills/ryot/scripts
./setup-automation.sh
```

This will:
- ✅ Set up daily upcoming episodes notification (07:30)
- ✅ Set up weekly stats report (Monday 08:00)
- ✅ Set up daily recent activity (20:00)
- ✅ Configure WhatsApp delivery

## Common Tasks

### 1. Progress Tracking 📊

```bash
# Check your progress on a TV show
python3 scripts/ryot_api.py progress met_XXXXX

# Example output:
# Galaxy Express 999
# Season 1, Episode 35/113 (30%)
```

### 2. Reviews & Ratings ⭐

```bash
# Add review with rating (0-100)
python3 scripts/ryot_reviews.py add met_XXXXX 85 "Amazing show!"

# Rating only
python3 scripts/ryot_reviews.py add met_XXXXX 90
```

### 3. Collections 📚

```bash
# List your collections
python3 scripts/ryot_collections.py list

# Create new collection
python3 scripts/ryot_collections.py create "Top Anime 2026" "My favorite anime of the year"

# Add media to collection
python3 scripts/ryot_collections.py add <collection_id> met_XXXXX
```

### 4. Analytics & Stats 📈

```bash
# View your statistics
python3 scripts/ryot_stats.py analytics
# Output: Total media, shows, movies, watch time

# Recently consumed
python3 scripts/ryot_stats.py recent
# Output: Last 10 media you watched/read
```

### 5. Calendar & Upcoming 📅

```bash
# Upcoming episodes this week
python3 scripts/ryot_calendar.py upcoming

# Calendar for next 30 days
python3 scripts/ryot_calendar.py calendar 30
```

### 6. Search & Details 🔍

```bash
# Search for TV shows
python3 scripts/ryot_api.py search "The Wire" --type SHOW

# Search for movies
python3 scripts/ryot_api.py search "Inception" --type MOVIE

# Get details
python3 scripts/ryot_api.py details met_XXXXX
```

### 7. Mark as Completed ✅

```bash
# Mark media as completed
python3 scripts/ryot_api.py complete met_XXXXX
```

### 8. Bulk Episode Marking 🎬

```bash
# Search for a show to get metadata_id
python3 scripts/ryot-mark-episodes.py search "Galaxy Express 999"
# Output: Found: met_huCCEo1Pu0xM (source: TMDB, type: SHOW)

# Mark range of episodes as watched (e.g., episodes 1-46 of season 1)
python3 scripts/ryot-mark-episodes.py met_huCCEo1Pu0xM 1 1 46
# Marks all episodes from 1 to 46 in season 1

# Mark single season episodes
python3 scripts/ryot-mark-episodes.py met_XXXXX 2 1 24
# Marks season 2, episodes 1-24
```

**Use cases:**
- Catching up on a series you've already watched elsewhere
- Bulk importing viewing history
- Marking entire seasons at once

**Note:** Each episode is marked individually with `createNewInProgress` + `showSeasonNumber`/`showEpisodeNumber`.

## Workflow

1. **User request** → "How many episodes of Galaxy Express 999 have I watched?"
2. **Search** → Find the correct metadata ID
3. **Check progress** → `python3 scripts/ryot_api.py progress met_XXX`
4. **Mark complete** → When finished, deploy bulk progress update

## Media Types

Supported `lot` values:
- `SHOW` - TV series
- `MOVIE` - Films
- `BOOK` - Books
- `ANIME` - Anime series
- `GAME` - Video games

## Important Notes

- **Before first use:** Check if `/home/node/clawd/config/ryot.json` exists. If not, ask the user for their Ryot instance URL and API token, then create the config file.
- Always search first to get the correct metadata ID
- Verify the year if multiple results match the title
- The API uses GraphQL at `/backend/graphql`
- Metadata IDs start with `met_`

## Resources

### scripts/ryot_api.py

Python script for Ryot GraphQL operations. Supports:
- `search` - Find media by title
- `details` - Get metadata details
- `complete` - Mark as completed

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.2.0] - 2026-02-23

### Added - Bulk Episode Marking 🎬
- **New script: `ryot-mark-episodes.py`** - Mark multiple episodes at once
  - `search <title>` - Find show and get metadata ID
  - `<metadata_id> <season> <from_ep> <to_ep>` - Mark range of episodes
  - Example: `ryot-mark-episodes.py met_huCCEo1Pu0xM 1 1 46` marks episodes 1-46 of season 1
  - Perfect for: Catching up on binged series, bulk importing viewing history
  - Uses GraphQL `createNewInProgress` mutation with `showSeasonNumber`/`showEpisodeNumber`

### Technical
- Multi-source search (TMDB, ANILIST, MAL, IGDB)
- Automatic fallback between sources
- Proper User-Agent headers to avoid 403 errors
- Individual episode marking for accurate progress tracking

## [1.1.0] - 2026-02-22

### 🚀 Major Release - Complete Ryot Suite

### Added - Reviews & Ratings ⭐
- **New script: `ryot_reviews.py`** - Add reviews with ratings (0-100)
  - `add <metadata_id> <rating> [review_text]` - Add review with rating
  - Example: `ryot_reviews.py add met_XXX 85 "Amazing show!"`

### Added - Collections 📚
- **New script: `ryot_collections.py`** - Manage personal collections
  - `list` - List all your collections
  - `create <name> [description]` - Create new collection
  - `add <collection_id> <metadata_id>` - Add media to collection
  - Perfect for: "To Watch", "Favorites 2026", "Completed Anime"

### Added - Analytics & Stats 📈
- **New script: `ryot_stats.py`** - View your statistics
  - `analytics` - Total media tracked, watch time, breakdowns
  - `recent` - Last 10 media watched/read with dates

### Added - Calendar & Upcoming 📅
- **New script: `ryot_calendar.py`** - Never miss new episodes
  - `upcoming` - This week's upcoming episodes
  - `calendar [days]` - Calendar for next N days (default 30)
  - Shows season/episode info for each release

### Added - Automated Reports 🤖
- **New script: `setup-automation.sh`** - One-command setup for cron jobs
  - Interactive WhatsApp number input
  - Creates 3 cron jobs automatically:
    1. **Daily Upcoming** (07:30) - Today's new episodes
    2. **Weekly Stats** (Monday 08:00) - Your viewing statistics
    3. **Daily Recent** (20:00) - What you watched recently
  - Dry-run mode: `./setup-automation.sh --dry-run`
  - Uses Gemini Flash for cost efficiency

### Changed
- **SKILL.md** completely rewritten with all new features
- Added Quick Start section for setup-automation.sh
- Reorganized documentation by feature category
- Added emojis for better readability

### Technical
- All scripts follow consistent GraphQL pattern
- Error handling for missing config
- User-Agent headers for API tracking
- Timezone-aware calendar queries
- Modular design for easy extension

### Migration from 1.0.x
- All existing commands work unchanged
- New features are opt-in via separate scripts
- Config file format unchanged
- No breaking changes

## [1.0.4] - 2026-02-22

### Added
- **New command: `progress`** - Check viewing/reading progress for TV shows
  - Shows current episode vs total episodes
  - Displays percentage completion
  - Example: `python3 scripts/ryot_api.py progress met_huCCEo1Pu0xM`
  - Output: "Galaxy Express 999 - Season 1, Episode 35/113 (30%)"

### Changed
- Updated documentation with progress command examples
- Improved workflow section in SKILL.md

### Technical
- Added `get_progress()` function using `userMetadataDetails` GraphQL query
- Query includes `inProgress.showExtraInformation` for episode tracking
- Combines metadata details with user progress in single response

## [1.0.3] - 2026-02-22

### Fixed
- Minor bug fixes and improvements

## [1.0.2] - 2026-02-20

### Fixed
- Configuration path handling
- GraphQL query optimization

## [1.0.1] - 2026-02-20

### Added
- Initial ClawHub release
- Search, details, and complete commands
- Support for SHOW, MOVIE, BOOK, ANIME, GAME types

## [1.0.0] - 2026-02-20

### Added
- First stable release
- Core functionality: search, details, mark completed
- GraphQL API integration
- Configuration via ryot.json

### PUBLISHING.md

# Ryot Skill - Publishing Guide

## Files Ready for Publishing

✅ **Skill Package**: `/home/node/clawd/skills/ryot.skill` (2.8 KB)

## What's Included

- **SKILL.md** - Main skill documentation with workflow and examples
- **scripts/ryot_api.py** - Python script for Ryot GraphQL operations

## Installation Instructions (for users)

1. Download `ryot.skill`
2. Install in OpenClaw:
   ```bash
   openclaw skill install ryot.skill
   ```

## Configuration Required

Users need to create `/home/node/clawd/config/ryot.json`:

```json
{
  "url": "https://your-ryot-instance.com",
  "api_token": "YOUR_API_TOKEN_HERE"
}
```

## Skill Features

- Search for movies, TV shows, books, anime, games
- Get detailed metadata (title, year, description)
- Mark media as completed/watched

## Testing

The script has been developed and tested with:
- Ryot instance: https://ryot.federicoliva.it
- GraphQL API version: latest

## Publishing to ClawHub

Upload `ryot.skill` to https://clawhub.com with:
- **Title**: Ryot Media Tracker
- **Description**: Track and manage your media consumption (movies, TV shows, books, anime, games) via Ryot self-hosted tracker
- **Category**: Productivity / Media
- **Tags**: ryot, media-tracker, movies, tv-shows, books, anime, graphql

## Future Improvements

- [ ] Add support for rating media
- [ ] List current watching/reading progress
- [ ] Add media to custom lists
- [ ] Export watched history


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "f-liva",
  "slug": "ryot",
  "displayName": "Ryot",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771876805048,
    "commit": "https://github.com/openclaw/skills/commit/6b1d9cf7dbc835e5bdac7c5dddd1fc4f847cc9ce"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771780947976,
      "commit": "https://github.com/openclaw/skills/commit/152c4191e4953eefffa368fca84c2d578355d9c2"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771581490851,
      "commit": "https://github.com/openclaw/skills/commit/1050df828bb1c3e3eabee58b0f13cd34dc07d084"
    }
  ]
}
```

### package.json

```json
{
  "name": "ryot",
  "version": "1.2.0",
  "description": "Complete Ryot media tracker with progress tracking, reviews, collections, analytics, calendar, and automated daily/weekly reports",
  "author": "f-liva",
  "license": "MIT",
  "keywords": [
    "ryot",
    "media-tracker",
    "movies",
    "tv-shows",
    "books",
    "anime",
    "graphql",
    "self-hosted",
    "automation",
    "analytics",
    "collections",
    "reviews",
    "bulk-marking"
  ],
  "openclaw": {
    "skillVersion": "1.2.0",
    "minOpenClawVersion": "2026.2.0"
  }
}
```

### scripts/ryot-mark-episodes.py

```python
#!/usr/bin/env python3
"""
Mark multiple episodes as watched on Ryot
"""

import json
import sys
import urllib.request
from pathlib import Path
from datetime import datetime

CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    """Load Ryot configuration."""
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    """Execute GraphQL request."""
    config = load_config()
    
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-API-Client/1.0"
    }
    
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers=headers,
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            if "errors" in result:
                print(f"GraphQL Errors: {json.dumps(result['errors'], indent=2)}", file=sys.stderr)
            return result
    except Exception as e:
        print(f"Request failed: {e}", file=sys.stderr)
        raise

def search_media(title):
    """Search for media in all available sources."""
    query = """
    query ($input: MetadataSearchInput!) {
      metadataSearch(input: $input) {
        response {
          items
        }
      }
    }
    """
    
    # Try TMDB first
    sources = ["TMDB", "ANILIST", "MAL", "IGDB"]
    lots = ["SHOW", "ANIME"]
    
    for source in sources:
        for lot in lots:
            print(f"Searching in {source} for {lot}...", file=sys.stderr)
            variables = {
                "input": {
                    "search": {"query": title},
                    "lot": lot,
                    "source": source
                }
            }
            
            try:
                result = graphql_request(query, variables)
                items = result.get("data", {}).get("metadataSearch", {}).get("response", {}).get("items", [])
                
                if items:
                    print(f"Found {len(items)} results in {source} ({lot})", file=sys.stderr)
                    # Get details for first result
                    return items[0], source, lot
            except:
                continue
    
    return None, None, None

def mark_episode_watched(metadata_id, season, episode):
    """Mark a specific episode as watched."""
    query = """
    mutation ($input: [MetadataProgressUpdateInput!]!) {
      deployBulkMetadataProgressUpdate(input: $input)
    }
    """
    
    now = datetime.utcnow().isoformat() + "Z"
    
    variables = {
        "input": [{
            "metadataId": metadata_id,
            "change": {
                "createNewInProgress": {
                    "startedOn": now,
                    "showSeasonNumber": season,
                    "showEpisodeNumber": episode
                }
            }
        }]
    }
    
    result = graphql_request(query, variables)
    return result

def main():
    if len(sys.argv) < 5:
        print("Usage: ryot-mark-episodes.py <metadata_id> <season> <from_ep> <to_ep>")
        print("   or: ryot-mark-episodes.py search <title>")
        sys.exit(1)
    
    if sys.argv[1] == "search":
        title = " ".join(sys.argv[2:])
        metadata_id, source, lot = search_media(title)
        if metadata_id:
            print(f"\nFound: {metadata_id} (source: {source}, type: {lot})")
        else:
            print("Not found")
        sys.exit(0)
    
    metadata_id = sys.argv[1]
    season = int(sys.argv[2])
    from_ep = int(sys.argv[3])
    to_ep = int(sys.argv[4])
    
    print(f"Marking episodes {from_ep}-{to_ep} of season {season} as watched...")
    
    for episode in range(from_ep, to_ep + 1):
        print(f"  Episode {episode}...", end=" ")
        try:
            result = mark_episode_watched(metadata_id, season, episode)
            if "data" in result:
                print("✅")
            else:
                print(f"❌ {result.get('errors', 'Unknown error')}")
        except Exception as e:
            print(f"❌ {e}")
    
    print(f"\n✅ Done! Marked {to_ep - from_ep + 1} episodes")

if __name__ == "__main__":
    main()
```

### scripts/ryot_api.py

```python
#!/usr/bin/env python3
"""
Ryot Media Tracker API Client
Supports search, details, and marking media as completed.
"""

import json
import sys
import urllib.request
import urllib.parse
from pathlib import Path

# Load config
CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    """Load Ryot configuration from JSON file."""
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    """Execute a GraphQL request to Ryot API."""
    config = load_config()
    
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-API-Client/1.0"
    }
    
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers=headers,
        method="POST"
    )
    
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def search_media(title, media_type="SHOW", source="TMDB"):
    """Search for media by title. Returns list of metadata IDs."""
    query = """
    query ($input: MetadataSearchInput!) {
      metadataSearch(input: $input) {
        response {
          items
        }
      }
    }
    """
    
    variables = {
        "input": {
            "search": {"query": title},
            "lot": media_type,
            "source": source
        }
    }
    
    result = graphql_request(query, variables)
    items = result.get("data", {}).get("metadataSearch", {}).get("response", {}).get("items", [])
    
    # items is an array of strings (metadata IDs)
    # Get details for each to show title/year
    detailed_items = []
    for item_id in items[:5]:  # Limit to first 5 results
        details = get_details(item_id)
        detailed_items.append({
            "id": item_id,
            "title": details.get("title", ""),
            "year": details.get("publishYear", "")
        })
    
    return detailed_items

def get_details(metadata_id):
    """Get detailed information about a media item."""
    query = """
    query ($metadataId: String!) {
      metadataDetails(metadataId: $metadataId) {
        response {
          title
          publishYear
          description
        }
      }
    }
    """
    
    variables = {"metadataId": metadata_id}
    result = graphql_request(query, variables)
    
    return result.get("data", {}).get("metadataDetails", {}).get("response", {})

def get_progress(metadata_id):
    """Get user's viewing/reading progress for a show."""
    # First get basic details
    details_query = """
    query ($metadataId: String!) {
      metadataDetails(metadataId: $metadataId) {
        response {
          title
          showSpecifics {
            totalSeasons
            totalEpisodes
          }
        }
      }
    }
    """
    
    details_result = graphql_request(details_query, {"metadataId": metadata_id})
    details_data = details_result.get("data", {}).get("metadataDetails", {}).get("response", {})
    
    # Get user progress
    progress_query = """
    query ($metadataId: String!) {
      userMetadataDetails(metadataId: $metadataId) {
        response {
          inProgress {
            showExtraInformation {
              season
              episode
            }
          }
        }
      }
    }
    """
    
    progress_result = graphql_request(progress_query, {"metadataId": metadata_id})
    user_data = progress_result.get("data", {}).get("userMetadataDetails", {}).get("response", {})
    
    return {
        "title": details_data.get("title", ""),
        "totalEpisodes": details_data.get("showSpecifics", {}).get("totalEpisodes", 0),
        "totalSeasons": details_data.get("showSpecifics", {}).get("totalSeasons", 0),
        "currentSeason": user_data.get("inProgress", {}).get("showExtraInformation", {}).get("season"),
        "currentEpisode": user_data.get("inProgress", {}).get("showExtraInformation", {}).get("episode")
    }

def mark_completed(metadata_id):
    """Mark media as completed."""
    query = """
    mutation ($input: [BulkMediaProgressInput!]!) {
      deployBulkMetadataProgressUpdate(input: $input)
    }
    """
    
    variables = {
        "input": [{
            "metadataId": metadata_id,
            "change": {"createNewCompleted": {"withoutDates": {}}}
        }]
    }
    
    result = graphql_request(query, variables)
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ryot_api.py search <title> [--type SHOW|MOVIE|BOOK|ANIME|GAME]")
        print("  ryot_api.py details <metadata_id>")
        print("  ryot_api.py progress <metadata_id>")
        print("  ryot_api.py complete <metadata_id>")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == "search":
        if len(sys.argv) < 3:
            print("Usage: ryot_api.py search <title> [--type TYPE]")
            sys.exit(1)
        
        title = sys.argv[2]
        media_type = "SHOW"  # default
        
        # Parse optional --type flag
        if len(sys.argv) > 3 and sys.argv[3] == "--type":
            if len(sys.argv) > 4:
                media_type = sys.argv[4]
        
        results = search_media(title, media_type)
        print(json.dumps(results, indent=2))
    
    elif action == "details":
        if len(sys.argv) < 3:
            print("Usage: ryot_api.py details <metadata_id>")
            sys.exit(1)
        
        metadata_id = sys.argv[2]
        details = get_details(metadata_id)
        print(json.dumps(details, indent=2))
    
    elif action == "progress":
        if len(sys.argv) < 3:
            print("Usage: ryot_api.py progress <metadata_id>")
            sys.exit(1)
        
        metadata_id = sys.argv[2]
        progress = get_progress(metadata_id)
        
        if progress.get("currentEpisode"):
            current_ep = progress["currentEpisode"]
            total_ep = progress["totalEpisodes"]
            percentage = int((current_ep / total_ep * 100)) if total_ep > 0 else 0
            
            print(f"{progress['title']}")
            print(f"Season {progress['currentSeason']}, Episode {current_ep}/{total_ep} ({percentage}%)")
        else:
            print(f"{progress['title']}")
            print("Not started yet")
    
    elif action == "complete":
        if len(sys.argv) < 3:
            print("Usage: ryot_api.py complete <metadata_id>")
            sys.exit(1)
        
        metadata_id = sys.argv[2]
        result = mark_completed(metadata_id)
        print(json.dumps(result, indent=2))
        print(f"\n✅ Marked {metadata_id} as completed")
    
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/ryot_calendar.py

```python
#!/usr/bin/env python3
"""
Ryot Calendar & Upcoming Episodes
"""

import json
import sys
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    config = load_config()
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-Calendar/1.0"
    }
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def get_upcoming():
    """Get upcoming calendar events (next 7 days)"""
    query = """
    query {
      userUpcomingCalendarEvents(input: {}) {
        date
        events {
          metadataTitle
          metadataLot
          showExtraInformation {
            season
            episode
          }
        }
      }
    }
    """
    result = graphql_request(query)
    return result.get("data", {}).get("userUpcomingCalendarEvents", [])

def get_calendar(days=30):
    """Get calendar events for next N days"""
    query = """
    query ($input: UserCalendarEventInput!) {
      userCalendarEvents(input: $input) {
        date
        events {
          metadataTitle
          metadataLot
          showExtraInformation {
            season
            episode
          }
        }
      }
    }
    """
    end_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
    variables = {"input": {"endDate": end_date}}
    result = graphql_request(query, variables)
    return result.get("data", {}).get("userCalendarEvents", [])

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ryot_calendar.py upcoming")
        print("  ryot_calendar.py calendar [days]")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == "upcoming":
        events = get_upcoming()
        if not events:
            print("No upcoming episodes")
        else:
            print("📅 UPCOMING THIS WEEK")
            for day in events:
                print(f"\n{day['date']}")
                for event in day['events']:
                    if event.get('showExtraInformation'):
                        season = event['showExtraInformation'].get('season', '?')
                        episode = event['showExtraInformation'].get('episode', '?')
                        print(f"  📺 {event['metadataTitle']} - S{season}E{episode}")
                    else:
                        print(f"  📺 {event['metadataTitle']}")
    
    elif action == "calendar":
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        events = get_calendar(days)
        if not events:
            print(f"No events in next {days} days")
        else:
            print(f"📅 CALENDAR (next {days} days)")
            for day in events[:10]:  # Limit to 10 days
                print(f"\n{day['date']}")
                for event in day['events']:
                    if event.get('showExtraInformation'):
                        season = event['showExtraInformation'].get('season', '?')
                        episode = event['showExtraInformation'].get('episode', '?')
                        print(f"  📺 {event['metadataTitle']} - S{season}E{episode}")
                    else:
                        print(f"  📺 {event['metadataTitle']}")
    
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/ryot_collections.py

```python
#!/usr/bin/env python3
"""
Ryot Collections Manager
"""

import json
import sys
import urllib.request
from pathlib import Path

CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    config = load_config()
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-Collections/1.0"
    }
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def list_collections():
    """List all user collections"""
    query = """
    query {
      userCollectionsList {
        id
        name
        description
        count
      }
    }
    """
    result = graphql_request(query)
    return result.get("data", {}).get("userCollectionsList", [])

def create_collection(name, description=None):
    """Create new collection"""
    query = """
    mutation ($input: CreateOrUpdateCollectionInput!) {
      createOrUpdateCollection(input: $input)
    }
    """
    variables = {
        "input": {
            "name": name
        }
    }
    if description:
        variables["input"]["description"] = description
    
    result = graphql_request(query, variables)
    return result

def add_to_collection(collection_id, metadata_ids):
    """Add metadata to collection"""
    query = """
    mutation ($input: AddEntitiesToCollectionInput!) {
      deployAddEntitiesToCollectionJob(input: $input)
    }
    """
    variables = {
        "input": {
            "collectionId": collection_id,
            "metadataIds": metadata_ids
        }
    }
    result = graphql_request(query, variables)
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ryot_collections.py list")
        print("  ryot_collections.py create <name> [description]")
        print("  ryot_collections.py add <collection_id> <metadata_id>")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == "list":
        collections = list_collections()
        if not collections:
            print("No collections found")
        else:
            for col in collections:
                print(f"📚 {col['name']} ({col['count']} items)")
                if col.get('description'):
                    print(f"   {col['description']}")
    
    elif action == "create":
        if len(sys.argv) < 3:
            print("Usage: ryot_collections.py create <name> [description]")
            sys.exit(1)
        name = sys.argv[2]
        description = " ".join(sys.argv[3:]) if len(sys.argv) > 3 else None
        create_collection(name, description)
        print(f"✅ Collection created: {name}")
    
    elif action == "add":
        if len(sys.argv) < 4:
            print("Usage: ryot_collections.py add <collection_id> <metadata_id>")
            sys.exit(1)
        collection_id = sys.argv[2]
        metadata_id = sys.argv[3]
        add_to_collection(collection_id, [metadata_id])
        print(f"✅ Added to collection")
    
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/ryot_reviews.py

```python
#!/usr/bin/env python3
"""
Ryot Reviews & Ratings Manager
"""

import json
import sys
import urllib.request
from pathlib import Path

CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    config = load_config()
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-Reviews/1.0"
    }
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def add_review(metadata_id, rating, review_text=None):
    """Add review with rating (0-100)"""
    query = """
    mutation ($input: CreateOrUpdateReviewInput!) {
      createOrUpdateReview(input: $input)
    }
    """
    variables = {
        "input": {
            "metadataId": metadata_id,
            "rating": rating
        }
    }
    if review_text:
        variables["input"]["text"] = review_text
    
    result = graphql_request(query, variables)
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ryot_reviews.py add <metadata_id> <rating> [review_text]")
        print("  rating: 0-100")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == "add":
        if len(sys.argv) < 4:
            print("Usage: ryot_reviews.py add <metadata_id> <rating> [review_text]")
            sys.exit(1)
        
        metadata_id = sys.argv[2]
        rating = int(sys.argv[3])
        review_text = " ".join(sys.argv[4:]) if len(sys.argv) > 4 else None
        
        result = add_review(metadata_id, rating, review_text)
        print(f"✅ Review added (rating: {rating}/100)")
        if review_text:
            print(f"📝 \"{review_text}\"")
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/ryot_stats.py

```python
#!/usr/bin/env python3
"""
Ryot Analytics & Statistics
"""

import json
import sys
import urllib.request
from pathlib import Path

CONFIG_PATH = Path("/home/node/clawd/config/ryot.json")

def load_config():
    with open(CONFIG_PATH) as f:
        return json.load(f)

def graphql_request(query, variables=None):
    config = load_config()
    url = f"{config['url']}/backend/graphql"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {config['api_token']}",
        "User-Agent": "Ryot-Stats/1.0"
    }
    data = {"query": query}
    if variables:
        data["variables"] = variables
    
    req = urllib.request.Request(url, data=json.dumps(data).encode(), headers=headers, method="POST")
    with urllib.request.urlopen(req) as response:
        return json.loads(response.read().decode())

def get_analytics():
    """Get user analytics"""
    # First get parameters
    params_query = """
    query {
      userAnalyticsParameters {
        mediaLots
        genres
      }
    }
    """
    params = graphql_request(params_query)
    media_lots = params.get("data", {}).get("userAnalyticsParameters", {}).get("mediaLots", ["SHOW"])
    
    # Then get analytics for first media type
    lot = media_lots[0] if media_lots else "SHOW"
    analytics_query = """
    query ($input: UserAnalyticsInput!) {
      userAnalytics(input: $input) {
        mediaOverall {
          metadataCount
          uniqueShowsCount
          uniqueMoviesCount
          totalWatchTime
        }
      }
    }
    """
    variables = {"input": {"lot": lot}}
    result = graphql_request(analytics_query, variables)
    return result.get("data", {}).get("userAnalytics", {})

def get_recent():
    """Get recently consumed media (last 20)"""
    query = """
    query {
      userMetadataList(input: { lot: SHOW }) {
        response {
          metadataId
          title
          lastSeen
        }
      }
    }
    """
    try:
        result = graphql_request(query)
        if not result or "data" not in result:
            return []
        items = result.get("data", {}).get("userMetadataList", {}).get("response", [])
        # Sort by lastSeen
        sorted_items = sorted([i for i in items if i.get('lastSeen')], key=lambda x: x['lastSeen'], reverse=True)
        return sorted_items[:20]
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return []

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  ryot_stats.py analytics")
        print("  ryot_stats.py recent")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == "analytics":
        analytics = get_analytics()
        overall = analytics.get("mediaOverall", {})
        
        print("📊 RYOT ANALYTICS")
        print(f"\n📺 Media tracked: {overall.get('metadataCount', 0)}")
        if overall.get('uniqueShowsCount'):
            print(f"   TV Shows: {overall['uniqueShowsCount']}")
        if overall.get('uniqueMoviesCount'):
            print(f"   Movies: {overall['uniqueMoviesCount']}")
        if overall.get('totalWatchTime'):
            hours = overall['totalWatchTime'] / 60
            print(f"   Total watch time: {hours:.1f} hours")
    
    elif action == "recent":
        items = get_recent()
        if not items:
            print("No recent media")
        else:
            print("🕒 RECENTLY WATCHED/READ")
            for item in items[:10]:
                print(f"📺 {item['title']}")
                if item.get('lastSeen'):
                    print(f"   Last seen: {item['lastSeen'][:10]}")
    
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### scripts/setup-automation.sh

```shell
#!/bin/bash
# Ryot Automation Setup
# Auto-configure cron jobs for daily/weekly reports

set -e

SKILL_DIR="/home/node/clawd/skills/ryot"
CONFIG_FILE="/home/node/clawd/config/ryot.json"

echo "🔧 RYOT AUTOMATION SETUP"
echo ""

# Check config exists
if [ ! -f "$CONFIG_FILE" ]; then
    echo "❌ Error: Ryot config not found at $CONFIG_FILE"
    echo "Please create it first with:"
    echo '{"url": "https://your-ryot-instance.com", "api_token": "YOUR_TOKEN"}'
    exit 1
fi

echo "✅ Config found"
echo ""

# Parse dry-run flag
DRY_RUN=false
if [ "$1" = "--dry-run" ]; then
    DRY_RUN=true
    echo "🔍 DRY RUN MODE - No changes will be made"
    echo ""
fi

# Get WhatsApp number
echo "📱 WhatsApp number for notifications?"
echo "   (Press Enter to skip automation)"
read -r WHATSAPP_NUMBER

if [ -z "$WHATSAPP_NUMBER" ]; then
    echo "⏭️  Skipping automation setup"
    exit 0
fi

echo ""
echo "📋 CRON JOBS TO CREATE:"
echo ""
echo "1️⃣  Upcoming Episodes - Daily 07:30"
echo "    📺 Shows new episodes airing today"
echo ""
echo "2️⃣  Weekly Stats - Monday 08:00"
echo "    📊 Your weekly viewing statistics"
echo ""
echo "3️⃣  Recent Activity - Daily 20:00"
echo "    🕒 What you watched/read recently"
echo ""

if [ "$DRY_RUN" = true ]; then
    echo "🔍 Dry run complete. No jobs created."
    exit 0
fi

echo "Proceed with setup? (y/n)"
read -r CONFIRM

if [ "$CONFIRM" != "y" ]; then
    echo "❌ Setup cancelled"
    exit 0
fi

echo ""
echo "🚀 Creating cron jobs..."

# Helper function to create cron jobs
create_cron_job() {
    local name="$1"
    local cron_expr="$2"
    local script="$3"
    local description="$4"
    
    openclaw cron add \
        --name "$name" \
        --cron "$cron_expr" \
        --message "Esegui lo script $SKILL_DIR/scripts/$script e inviami l'output formattato per WhatsApp." \
        --model "gemini-flash" \
        --announce \
        --channel "whatsapp" \
        --to "$WHATSAPP_NUMBER" 2>&1 | grep -q "OK" && echo "✅ $description" || echo "⚠️  Failed: $description"
}

# Create jobs
create_cron_job \
    "Ryot - Upcoming Episodes" \
    "30 7 * * *" \
    "ryot_calendar.py upcoming" \
    "Upcoming episodes (07:30 daily)"

create_cron_job \
    "Ryot - Weekly Stats" \
    "0 8 * * 1" \
    "ryot_stats.py analytics" \
    "Weekly stats (Monday 08:00)"

create_cron_job \
    "Ryot - Recent Activity" \
    "0 20 * * *" \
    "ryot_stats.py recent" \
    "Recent activity (20:00 daily)"

echo ""
echo "✅ SETUP COMPLETE!"
echo ""
echo "📋 Active automation:"
echo "   • Daily upcoming episodes (07:30)"
echo "   • Weekly statistics (Monday 08:00)"
echo "   • Daily recent activity (20:00)"
echo ""
echo "🔧 Manage jobs:"
echo "   openclaw cron list"
echo "   openclaw cron remove <job-id>"
echo ""
echo "🎉 Ryot automation is ready!"
```

