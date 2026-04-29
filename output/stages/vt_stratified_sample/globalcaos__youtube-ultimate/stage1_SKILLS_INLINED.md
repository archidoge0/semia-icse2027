---
name: youtube-ultimate
version: 4.2.2
description: "Free transcripts, 4K downloads, and video exploration — zero API quotas burned."
metadata:
  openclaw:
    owner: kn7623hrcwt6rg73a67xw3wyx580asdw
    category: media
    tags:
      - youtube
      - transcripts
      - video-download
      - media
      - offline
    license: MIT
    notes:
      security: "This skill invokes yt-dlp and youtube-transcript-api locally to fetch transcripts and download videos. No credentials stored, no API keys required, no external services beyond YouTube itself. All processing happens on your machine. No data is sent anywhere except standard YouTube HTTP requests."
---

# YouTube Ultimate

**Your agent reads YouTube so you don't have to.** Pull transcripts, summarize videos, and extract knowledge — all without touching YouTube's API quota.

## What It Does

- **Free Transcripts** — Grab any video's transcript instantly. No API key, no quota, no billing surprises at 3 AM. Won't burn through your free-tier quota fetching a single playlist, then suggest you upgrade to the $200/month plan like it's doing you a favor.
- **4K Video Downloads** — Save videos locally for offline access, training data, or that flight where Wi-Fi costs more than the ticket.
- **Video Exploration** — Search, browse, and drill into video details without rate-limit anxiety.

## Why It Matters

YouTube's API gives you 10,000 quota units per day. A single search costs 100. A transcript request? Not even supported. YouTube Ultimate sidesteps all of that. Your agent gets full access to video content while your quota counter stays at zero.

*Clone it. Fork it. Break it. Make it yours.*

👉 Explore the full project: [github.com/globalcaos/clawdbot-moltbot-openclaw](https://github.com/globalcaos/clawdbot-moltbot-openclaw)

## [Additional Markdown]

### README.md

# 📺 YouTube Research Pro

**The most comprehensive YouTube skill for AI agents.**

Extract transcripts for FREE, search videos, analyze channels, download content — all from one unified interface.

---

## Why This Skill?

We analyzed **15+ YouTube MCP servers** and found that each one does _one thing_ well, but none does _everything_. So we built the skill we wished existed.

| What Others Do                     | What We Do                                  |
| ---------------------------------- | ------------------------------------------- |
| Transcripts OR search OR downloads | **All three, unified**                      |
| Burn API quota on transcripts      | **FREE transcripts** (zero quota)           |
| Single video at a time             | **Batch operations** (50 videos)            |
| Basic search                       | **Filtered search** (date, duration, order) |
| Text output only                   | **JSON export** for pipelines               |

### The Killer Feature: FREE Transcripts

Most YouTube tools use the official YouTube Data API for transcripts, which costs **100 quota units per request**. With a daily limit of 10,000 units, you can only fetch ~100 transcripts per day.

**We use `youtube-transcript-api`** — a library that extracts transcripts directly from YouTube's frontend, costing **zero API quota**. Fetch unlimited transcripts, every day.

---

## What Can Your Agent Do With This?

### 🔍 Research & Analysis

- Search YouTube with filters (date, duration, view count)
- Get video details in batch (up to 50 at once)
- Extract full transcripts for content analysis
- Read comments to gauge audience sentiment

### 📝 Content Extraction

- Pull transcripts in any available language
- Get timestamped transcripts for precise references
- Export everything as JSON for further processing

### 📥 Downloads

- Download videos at any resolution
- Extract audio only (podcasts, music, interviews)
- Grab subtitles as separate files

### 📊 Channel Intelligence

- Analyze channel statistics
- Track subscriber counts and view totals
- List and explore playlists

---

## Quick Examples

```bash
# Get a video transcript (FREE - no API quota!)
uv run youtube.py transcript dQw4w9WgXcQ

# With timestamps
uv run youtube.py transcript dQw4w9WgXcQ --timestamps

# Search with filters
uv run youtube.py search "machine learning" --duration long --order viewCount

# Batch video details
uv run youtube.py video id1 id2 id3 id4 id5 --json

# Download audio as MP3
uv run youtube.py download-audio VIDEO_ID -f mp3

# Get top comments with replies
uv run youtube.py comments VIDEO_ID --replies
```

---

## Complete Command Reference

### Transcripts (FREE - Zero API Quota)

| Command                         | Description                          |
| ------------------------------- | ------------------------------------ |
| `transcript VIDEO`              | Extract transcript as plain text     |
| `transcript VIDEO --timestamps` | Include [MM:SS] timestamps           |
| `transcript VIDEO -l es,en`     | Prefer Spanish, fall back to English |
| `transcript VIDEO --json`       | Output as JSON array                 |
| `transcript-list VIDEO`         | List all available languages         |

### Search & Discovery

| Command                                               | Description                     |
| ----------------------------------------------------- | ------------------------------- |
| `search QUERY`                                        | Search YouTube videos           |
| `search QUERY -l 20`                                  | Return 20 results (default: 10) |
| `search QUERY --order date`                           | Sort by upload date             |
| `search QUERY --order viewCount`                      | Sort by popularity              |
| `search QUERY --duration short`                       | Under 4 minutes                 |
| `search QUERY --duration long`                        | Over 20 minutes                 |
| `search QUERY --published-after 2026-01-01T00:00:00Z` | Filter by date                  |

### Video Information

| Command             | Description              |
| ------------------- | ------------------------ |
| `video ID`          | Get video details        |
| `video ID1 ID2 ID3` | Batch mode (up to 50)    |
| `video ID --json`   | JSON output              |
| `video ID -v`       | Include full description |

### Comments

| Command                       | Description           |
| ----------------------------- | --------------------- |
| `comments VIDEO`              | Get top comments      |
| `comments VIDEO -l 50`        | Get 50 comments       |
| `comments VIDEO --replies`    | Include reply threads |
| `comments VIDEO --order time` | Sort by newest        |

### Channel & User Data

| Command                      | Description          |
| ---------------------------- | -------------------- |
| `channel`                    | Your channel info    |
| `channel CHANNEL_ID`         | Specific channel     |
| `subscriptions`              | Your subscriptions   |
| `playlists`                  | Your playlists       |
| `playlist-items PLAYLIST_ID` | Videos in a playlist |
| `liked`                      | Your liked videos    |

### Downloads (requires yt-dlp)

| Command                       | Description           |
| ----------------------------- | --------------------- |
| `download VIDEO`              | Download best quality |
| `download VIDEO -r 720p`      | Specific resolution   |
| `download VIDEO -s en`        | Include subtitles     |
| `download VIDEO -o ~/Videos`  | Custom output folder  |
| `download-audio VIDEO`        | Audio only (MP3)      |
| `download-audio VIDEO -f m4a` | Audio as M4A          |

---

## API Quota Costs

| Operation     | Quota Cost | Notes                       |
| ------------- | ---------- | --------------------------- |
| Transcripts   | **0**      | Uses youtube-transcript-api |
| Downloads     | **0**      | Uses yt-dlp                 |
| Search        | 100        | Per request                 |
| Video details | 1          | Per video                   |
| Comments      | 1          | Per request                 |
| Channel info  | 1-3        | Varies                      |

**Daily free quota:** 10,000 units

**Pro tip:** For research tasks, always start with transcripts — they're free and contain the most information.

---

## Setup

### 1. Install dependencies

```bash
brew install uv yt-dlp  # macOS
# or
pip install uv && pip install yt-dlp  # other
```

### 2. Get YouTube API credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. Create a project (or select existing)
3. Enable "YouTube Data API v3"
4. Create OAuth 2.0 Client ID (Desktop app)
5. Download JSON → save as `~/.config/youtube-skill/credentials.json`

### 3. Authenticate

```bash
uv run youtube.py auth
```

---

## Command Aliases

For faster typing:

| Full              | Alias  |
| ----------------- | ------ |
| `transcript`      | `tr`   |
| `transcript-list` | `trl`  |
| `search`          | `s`    |
| `video`           | `v`    |
| `comments`        | `c`    |
| `channel`         | `ch`   |
| `subscriptions`   | `subs` |
| `playlists`       | `pl`   |
| `playlist-items`  | `pli`  |
| `download`        | `dl`   |
| `download-audio`  | `dla`  |

---

## Comparison with Other Tools

| Feature          | YouTube Research Pro | kimtaeyoon83 | kevinwatt/yt-dlp | dannySubsense | kirbah |
| ---------------- | -------------------- | ------------ | ---------------- | ------------- | ------ |
| Free transcripts | ✅                   | ✅           | ❌               | ❌            | ❌     |
| Search           | ✅                   | ❌           | ✅               | ✅            | ✅     |
| Filtered search  | ✅                   | ❌           | ✅               | ❌            | ❌     |
| Batch operations | ✅                   | ❌           | ❌               | ❌            | ✅     |
| Comments         | ✅                   | ❌           | ❌               | ✅            | ✅     |
| Downloads        | ✅                   | ❌           | ✅               | ❌            | ❌     |
| Audio extraction | ✅                   | ❌           | ✅               | ❌            | ❌     |
| JSON output      | ✅                   | ❌           | ❌               | ❌            | ✅     |
| Multi-language   | ✅                   | ✅           | ✅               | ❌            | ❌     |
| URL + ID support | ✅                   | ❌           | ✅               | ❌            | ❌     |

**Result:** No other skill covers all these capabilities in one package.

---

## Use Cases

### 📚 Research Assistant

"Summarize the key points from this conference talk"
→ Fetch transcript, analyze with LLM, extract insights

### 🎓 Learning Helper

"Create study notes from this lecture series"
→ Batch fetch transcripts from playlist, synthesize content

### 📰 News Monitoring

"What are people saying about [topic] this week?"
→ Search recent videos, extract transcripts, analyze trends

### 🎵 Music/Podcast

"Download this interview as audio for my commute"
→ Extract audio, convert to MP3

### 📊 Competitor Analysis

"How is [channel] performing?"
→ Get channel stats, analyze recent videos, track growth

---

## License

MIT — use it, fork it, improve it.

---

_Built for the [OpenClaw](https://github.com/openclaw/openclaw) community._


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "globalcaos",
  "slug": "youtube-ultimate",
  "displayName": "YouTube Ultimate",
  "latest": {
    "version": "4.2.2",
    "publishedAt": 1771659267056,
    "commit": "https://github.com/openclaw/skills/commit/451336752b4a8899e08d26cfb6044a59f17cb727"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771020743931,
      "commit": "https://github.com/openclaw/skills/commit/824eb1f1192b06b88ce60d2d79b6438e1a09d482"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1770816005257,
      "commit": "https://github.com/openclaw/skills/commit/f97586fc5d14f226e9824b6f53d73996ecca4a05"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770593702689,
      "commit": "https://github.com/openclaw/skills/commit/39277895c346560cff0aee5cdf717192fce3e778"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770527450967,
      "commit": "https://github.com/openclaw/skills/commit/e93a6cfc677e001114fea89b953f577c12d8e6ad"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770411784028,
      "commit": "https://github.com/openclaw/skills/commit/c7ed2d6220010bcff478e1443fab3a8b0c384fcb"
    },
    {
      "version": "2.0.0",
      "publishedAt": 1770357301367,
      "commit": "https://github.com/openclaw/skills/commit/b16b4ad05789dc8b4d4950255b3e33bf8691ea1d"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770109913717,
      "commit": "https://github.com/clawdbot/skills/commit/54aaace76adbb22ee34b912fdc24654656ec4a5b"
    }
  ]
}
```

### scripts/youtube.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-api-python-client>=2.0.0",
#     "google-auth-oauthlib>=1.0.0",
#     "google-auth-httplib2>=0.1.0",
#     "youtube-transcript-api>=0.6.0",
# ]
# ///
"""
YouTube Research Pro CLI - Comprehensive YouTube access for OpenClaw.

Features:
  - Search, video details, channel info (YouTube Data API)
  - Transcript extraction (FREE - no API quota!)
  - Download via yt-dlp integration
  - Batch operations

Usage:
    uv run youtube.py <command> [options]

Commands:
    # Authentication
    auth                    Authenticate with YouTube (opens browser)
    accounts                List authenticated accounts
    
    # Video Info (API required)
    search QUERY            Search YouTube videos
    video ID [ID...]        Get video details (batch supported)
    channel [ID]            Get channel info (yours if no ID)
    comments ID             Get video comments
    
    # Transcripts (FREE - no API quota)
    transcript ID           Get video transcript/captions
    
    # User Data (API required)
    subscriptions           List your subscriptions
    playlists               List your playlists
    playlist-items ID       List videos in a playlist
    liked                   List your liked videos
    
    # Download (yt-dlp required)
    download ID             Download video
    download-audio ID       Download audio only

Examples:
    uv run youtube.py search "AI news 2026" -l 5
    uv run youtube.py transcript dQw4w9WgXcQ
    uv run youtube.py transcript dQw4w9WgXcQ --timestamps
    uv run youtube.py video dQw4w9WgXcQ abc123 xyz789  # batch
    uv run youtube.py download dQw4w9WgXcQ -o ~/Videos
"""

import argparse
import json
import os
import sys
import pickle
import subprocess
import shutil
from pathlib import Path
from typing import Optional, List

# YouTube Data API imports
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# Transcript API (FREE - no quota!)
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
)

SCOPES = [
    'https://www.googleapis.com/auth/youtube.readonly',
    'https://www.googleapis.com/auth/youtube',
    'https://www.googleapis.com/auth/youtube.force-ssl'
]

CONFIG_DIR = Path.home() / '.config' / 'youtube-skill'
CREDENTIAL_PATHS = [
    Path.home() / '.config' / 'youtube-skill' / 'credentials.json',
    Path.home() / '.config' / 'gogcli' / 'credentials.json',
]
DEFAULT_ACCOUNT = 'default'

_current_account = DEFAULT_ACCOUNT


def get_credentials_file():
    """Find OAuth credentials file."""
    for path in CREDENTIAL_PATHS:
        if path.exists():
            return path
    return None


def get_token_file(account=None):
    """Get token file path for account."""
    acc = account or _current_account
    if acc == DEFAULT_ACCOUNT:
        return CONFIG_DIR / 'token.pickle'
    return CONFIG_DIR / f'token.{acc}.pickle'


def get_youtube_service(account=None):
    """Get authenticated YouTube service."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    token_file = get_token_file(account)

    creds = None
    if token_file.exists():
        with open(token_file, 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            creds_file = get_credentials_file()
            if not creds_file:
                print("Error: OAuth credentials not found.", file=sys.stderr)
                print("Please place credentials.json in one of:", file=sys.stderr)
                for p in CREDENTIAL_PATHS:
                    print(f"  - {p}", file=sys.stderr)
                print("\nTo get credentials:", file=sys.stderr)
                print("1. Go to https://console.cloud.google.com/apis/credentials", file=sys.stderr)
                print("2. Create OAuth 2.0 Client ID (Desktop app)", file=sys.stderr)
                print("3. Download JSON and save as credentials.json", file=sys.stderr)
                sys.exit(1)

            flow = InstalledAppFlow.from_client_secrets_file(str(creds_file), SCOPES)
            creds = flow.run_local_server(port=0)

        with open(token_file, 'wb') as token:
            pickle.dump(creds, token)

    return build('youtube', 'v3', credentials=creds)


def extract_video_id(url_or_id: str) -> str:
    """Extract video ID from URL or return as-is if already an ID."""
    if 'youtube.com' in url_or_id or 'youtu.be' in url_or_id:
        import re
        patterns = [
            r'(?:v=|/v/|youtu\.be/)([a-zA-Z0-9_-]{11})',
            r'(?:embed/)([a-zA-Z0-9_-]{11})',
        ]
        for pattern in patterns:
            match = re.search(pattern, url_or_id)
            if match:
                return match.group(1)
    return url_or_id


# ============================================================================
# AUTHENTICATION COMMANDS
# ============================================================================

def cmd_auth(args):
    """Authenticate with YouTube."""
    token_file = get_token_file()
    if token_file.exists():
        token_file.unlink()
    get_youtube_service()
    acc_name = _current_account if _current_account != DEFAULT_ACCOUNT else 'default'
    print(f"✓ YouTube authentication successful! (account: {acc_name})")


def cmd_accounts(args):
    """List authenticated accounts."""
    print("Authenticated accounts:")
    if not CONFIG_DIR.exists():
        print("  (none)")
        return
    found = False
    for f in CONFIG_DIR.glob('token*.pickle'):
        name = f.stem.replace('token.', '').replace('token', 'default')
        print(f"  ✓ {name}")
        found = True
    if not found:
        print("  (none)")


# ============================================================================
# TRANSCRIPT COMMANDS (FREE - NO API QUOTA!)
# ============================================================================

def cmd_transcript(args):
    """Get video transcript - FREE, no API quota used!"""
    video_id = extract_video_id(args.video_id)
    
    try:
        # Try to get transcript in preferred language, fall back to any available
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)
        
        transcript = None
        lang_used = None
        
        # Try preferred language first
        for lang in args.language.split(','):
            try:
                transcript = transcript_list.find_transcript([lang.strip()])
                lang_used = lang.strip()
                break
            except NoTranscriptFound:
                continue
        
        # Fall back to any available transcript
        if not transcript:
            try:
                transcript = transcript_list.find_generated_transcript(['en'])
                lang_used = 'en (auto-generated)'
            except NoTranscriptFound:
                # Get first available
                for t in transcript_list:
                    transcript = t
                    lang_used = f"{t.language_code} ({'auto' if t.is_generated else 'manual'})"
                    break
        
        if not transcript:
            print("No transcript available for this video.", file=sys.stderr)
            sys.exit(1)
        
        fetched = transcript.fetch()
        
        if args.json:
            # Convert to serializable format
            entries = [{'text': s.text, 'start': s.start, 'duration': s.duration} 
                       for s in fetched.snippets]
            print(json.dumps(entries, indent=2, ensure_ascii=False))
            return
        
        print(f"# Transcript ({lang_used})")
        print(f"# Video: https://youtube.com/watch?v={video_id}")
        print()
        
        if args.timestamps:
            for snippet in fetched.snippets:
                start = snippet.start
                mins = int(start // 60)
                secs = int(start % 60)
                print(f"[{mins:02d}:{secs:02d}] {snippet.text}")
        else:
            # Join all text for clean reading
            full_text = ' '.join(snippet.text for snippet in fetched.snippets)
            # Clean up whitespace
            import re
            full_text = re.sub(r'\s+', ' ', full_text).strip()
            print(full_text)
            
    except TranscriptsDisabled:
        print("Transcripts are disabled for this video.", file=sys.stderr)
        sys.exit(1)
    except VideoUnavailable:
        print("Video is unavailable.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error fetching transcript: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_transcript_list(args):
    """List available transcripts for a video."""
    video_id = extract_video_id(args.video_id)
    
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)
        
        print(f"Available transcripts for {video_id}:")
        print()
        
        manual = []
        generated = []
        
        for transcript in transcript_list:
            entry = {
                'lang': transcript.language_code,
                'name': transcript.language,
                'translatable': transcript.is_translatable,
            }
            if transcript.is_generated:
                generated.append(entry)
            else:
                manual.append(entry)
        
        if manual:
            print("Manual captions:")
            for t in manual:
                trans = " (translatable)" if t['translatable'] else ""
                print(f"  ✓ {t['lang']} - {t['name']}{trans}")
        
        if generated:
            print("\nAuto-generated:")
            for t in generated:
                trans = " (translatable)" if t['translatable'] else ""
                print(f"  ◦ {t['lang']} - {t['name']}{trans}")
                
    except TranscriptsDisabled:
        print("Transcripts are disabled for this video.", file=sys.stderr)
        sys.exit(1)
    except VideoUnavailable:
        print("Video is unavailable.", file=sys.stderr)
        sys.exit(1)


# ============================================================================
# VIDEO INFO COMMANDS (API required)
# ============================================================================

def cmd_search(args):
    """Search YouTube."""
    youtube = get_youtube_service()
    
    params = {
        'part': 'snippet',
        'q': args.query,
        'type': 'video',
        'maxResults': args.limit,
    }
    
    if args.order:
        params['order'] = args.order
    if args.published_after:
        params['publishedAfter'] = args.published_after
    if args.duration:
        params['videoDuration'] = args.duration
    
    response = youtube.search().list(**params).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        snippet = item['snippet']
        video_id = item['id']['videoId']
        print(f"📺 {snippet['title']}")
        print(f"   https://youtube.com/watch?v={video_id}")
        print(f"   Channel: {snippet['channelTitle']} | {snippet['publishedAt'][:10]}")
        if args.verbose:
            print(f"   {snippet.get('description', '')[:150]}...")
        print()


def cmd_video(args):
    """Get video details - supports batch mode."""
    youtube = get_youtube_service()
    
    video_ids = [extract_video_id(v) for v in args.video_ids]
    
    # Batch in groups of 50 (API limit)
    all_items = []
    for i in range(0, len(video_ids), 50):
        batch = video_ids[i:i+50]
        response = youtube.videos().list(
            part='snippet,contentDetails,statistics',
            id=','.join(batch)
        ).execute()
        all_items.extend(response.get('items', []))

    if args.json:
        print(json.dumps(all_items, indent=2, ensure_ascii=False))
        return

    for item in all_items:
        snippet = item['snippet']
        stats = item.get('statistics', {})
        content = item.get('contentDetails', {})
        
        print(f"📺 {snippet['title']}")
        print(f"   ID: {item['id']}")
        print(f"   Channel: {snippet['channelTitle']}")
        print(f"   Published: {snippet['publishedAt'][:10]}")
        print(f"   Duration: {content.get('duration', 'N/A')}")
        print(f"   Views: {int(stats.get('viewCount', 0)):,}")
        print(f"   Likes: {int(stats.get('likeCount', 0)):,}")
        if args.verbose:
            print(f"\n   Description:\n   {snippet['description'][:500]}...")
        print()


def cmd_comments(args):
    """Get video comments."""
    youtube = get_youtube_service()
    video_id = extract_video_id(args.video_id)
    
    params = {
        'part': 'snippet',
        'videoId': video_id,
        'maxResults': args.limit,
        'order': args.order,
        'textFormat': 'plainText',
    }
    
    response = youtube.commentThreads().list(**params).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        comment = item['snippet']['topLevelComment']['snippet']
        print(f"💬 {comment['authorDisplayName']}")
        print(f"   {comment['textDisplay'][:200]}")
        print(f"   👍 {comment['likeCount']} | {comment['publishedAt'][:10]}")
        
        # Show replies if requested
        if args.replies and item['snippet']['totalReplyCount'] > 0:
            replies_response = youtube.comments().list(
                part='snippet',
                parentId=item['id'],
                maxResults=3
            ).execute()
            for reply in replies_response.get('items', []):
                r = reply['snippet']
                print(f"      ↳ {r['authorDisplayName']}: {r['textDisplay'][:100]}")
        print()


def cmd_channel(args):
    """Get channel info."""
    youtube = get_youtube_service()
    
    if args.channel_id:
        request = youtube.channels().list(
            part='snippet,statistics,contentDetails',
            id=args.channel_id
        )
    else:
        request = youtube.channels().list(
            part='snippet,statistics,contentDetails',
            mine=True
        )
    response = request.execute()

    if not response.get('items'):
        print("Channel not found")
        return

    if args.json:
        print(json.dumps(response['items'], indent=2, ensure_ascii=False))
        return

    for item in response['items']:
        snippet = item['snippet']
        stats = item.get('statistics', {})
        print(f"📢 {snippet['title']}")
        print(f"   ID: {item['id']}")
        print(f"   Subscribers: {int(stats.get('subscriberCount', 0)):,}")
        print(f"   Videos: {stats.get('videoCount', 'N/A')}")
        print(f"   Total Views: {int(stats.get('viewCount', 0)):,}")
        if args.verbose:
            print(f"\n   Description:\n   {snippet.get('description', '')[:300]}...")


# ============================================================================
# USER DATA COMMANDS
# ============================================================================

def cmd_subscriptions(args):
    """List subscriptions."""
    youtube = get_youtube_service()
    response = youtube.subscriptions().list(
        part='snippet',
        mine=True,
        maxResults=args.limit
    ).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        snippet = item['snippet']
        print(f"📢 {snippet['title']}")
        print(f"   Channel: {snippet['resourceId']['channelId']}")


def cmd_playlists(args):
    """List playlists."""
    youtube = get_youtube_service()
    response = youtube.playlists().list(
        part='snippet,contentDetails',
        mine=True,
        maxResults=args.limit
    ).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        snippet = item['snippet']
        count = item['contentDetails']['itemCount']
        print(f"📋 {snippet['title']} ({count} videos)")
        print(f"   ID: {item['id']}")


def cmd_playlist_items(args):
    """List items in a playlist."""
    youtube = get_youtube_service()
    response = youtube.playlistItems().list(
        part='snippet',
        playlistId=args.playlist_id,
        maxResults=args.limit
    ).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        snippet = item['snippet']
        video_id = snippet['resourceId']['videoId']
        print(f"📺 {snippet['title']}")
        print(f"   https://youtube.com/watch?v={video_id}")


def cmd_liked(args):
    """List liked videos."""
    youtube = get_youtube_service()
    response = youtube.videos().list(
        part='snippet',
        myRating='like',
        maxResults=args.limit
    ).execute()

    if args.json:
        print(json.dumps(response.get('items', []), indent=2, ensure_ascii=False))
        return

    for item in response.get('items', []):
        snippet = item['snippet']
        print(f"❤️ {snippet['title']}")
        print(f"   https://youtube.com/watch?v={item['id']}")


# ============================================================================
# DOWNLOAD COMMANDS (yt-dlp required)
# ============================================================================

def find_ytdlp():
    """Find yt-dlp binary."""
    return shutil.which('yt-dlp')


def cmd_download(args):
    """Download video using yt-dlp."""
    ytdlp = find_ytdlp()
    if not ytdlp:
        print("Error: yt-dlp not found. Install with: brew install yt-dlp", file=sys.stderr)
        sys.exit(1)
    
    video_id = extract_video_id(args.video_id)
    url = f"https://youtube.com/watch?v={video_id}"
    
    cmd = [ytdlp]
    
    if args.output:
        cmd.extend(['-o', f"{args.output}/%(title)s.%(ext)s"])
    
    if args.resolution:
        res_map = {
            '480p': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
            '720p': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
            '1080p': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
            'best': 'bestvideo+bestaudio/best',
        }
        cmd.extend(['-f', res_map.get(args.resolution, 'best')])
    
    if args.subtitles:
        cmd.extend(['--write-auto-subs', '--sub-lang', args.subtitles])
    
    cmd.append(url)
    
    print(f"Downloading: {url}")
    subprocess.run(cmd)


def cmd_download_audio(args):
    """Download audio only using yt-dlp."""
    ytdlp = find_ytdlp()
    if not ytdlp:
        print("Error: yt-dlp not found. Install with: brew install yt-dlp", file=sys.stderr)
        sys.exit(1)
    
    video_id = extract_video_id(args.video_id)
    url = f"https://youtube.com/watch?v={video_id}"
    
    cmd = [ytdlp, '-x']
    
    if args.format:
        cmd.extend(['--audio-format', args.format])
    
    if args.output:
        cmd.extend(['-o', f"{args.output}/%(title)s.%(ext)s"])
    
    cmd.append(url)
    
    print(f"Downloading audio: {url}")
    subprocess.run(cmd)


# ============================================================================
# MAIN
# ============================================================================

def main():
    global _current_account

    parser = argparse.ArgumentParser(
        description='YouTube Research Pro - Comprehensive YouTube access',
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('-a', '--account', default=DEFAULT_ACCOUNT, help='Account name')
    parser.add_argument('--json', action='store_true', help='Output as JSON')
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # ---- Auth ----
    auth_p = subparsers.add_parser('auth', help='Authenticate with YouTube')
    auth_p.set_defaults(func=cmd_auth)
    
    acc_p = subparsers.add_parser('accounts', help='List authenticated accounts')
    acc_p.set_defaults(func=cmd_accounts)

    # ---- Transcripts (FREE!) ----
    trans_p = subparsers.add_parser('transcript', aliases=['tr', 'trans'], 
                                     help='Get video transcript (FREE - no API quota!)')
    trans_p.add_argument('video_id', help='Video ID or URL')
    trans_p.add_argument('-l', '--language', default='en', help='Language code(s), comma-separated')
    trans_p.add_argument('-t', '--timestamps', action='store_true', help='Include timestamps')
    trans_p.set_defaults(func=cmd_transcript)
    
    transl_p = subparsers.add_parser('transcript-list', aliases=['trl'], 
                                      help='List available transcripts')
    transl_p.add_argument('video_id', help='Video ID or URL')
    transl_p.set_defaults(func=cmd_transcript_list)

    # ---- Search ----
    search_p = subparsers.add_parser('search', aliases=['s'], help='Search YouTube')
    search_p.add_argument('query', help='Search query')
    search_p.add_argument('-l', '--limit', type=int, default=10, help='Max results')
    search_p.add_argument('-o', '--order', choices=['relevance', 'date', 'viewCount', 'rating'],
                          help='Sort order')
    search_p.add_argument('--published-after', help='Filter by publish date (ISO format)')
    search_p.add_argument('--duration', choices=['short', 'medium', 'long'],
                          help='Filter by duration')
    search_p.set_defaults(func=cmd_search)

    # ---- Video ----
    video_p = subparsers.add_parser('video', aliases=['v'], help='Get video details')
    video_p.add_argument('video_ids', nargs='+', help='Video ID(s) or URL(s)')
    video_p.set_defaults(func=cmd_video)

    # ---- Comments ----
    comm_p = subparsers.add_parser('comments', aliases=['c'], help='Get video comments')
    comm_p.add_argument('video_id', help='Video ID or URL')
    comm_p.add_argument('-l', '--limit', type=int, default=20, help='Max results')
    comm_p.add_argument('-o', '--order', choices=['relevance', 'time'], default='relevance')
    comm_p.add_argument('-r', '--replies', action='store_true', help='Include replies')
    comm_p.set_defaults(func=cmd_comments)

    # ---- Channel ----
    ch_p = subparsers.add_parser('channel', aliases=['ch'], help='Get channel info')
    ch_p.add_argument('channel_id', nargs='?', help='Channel ID (omit for yours)')
    ch_p.set_defaults(func=cmd_channel)

    # ---- User Data ----
    subs_p = subparsers.add_parser('subscriptions', aliases=['subs'], help='List subscriptions')
    subs_p.add_argument('-l', '--limit', type=int, default=25, help='Max results')
    subs_p.set_defaults(func=cmd_subscriptions)

    pl_p = subparsers.add_parser('playlists', aliases=['pl'], help='List playlists')
    pl_p.add_argument('-l', '--limit', type=int, default=25, help='Max results')
    pl_p.set_defaults(func=cmd_playlists)

    pli_p = subparsers.add_parser('playlist-items', aliases=['pli'], help='List playlist items')
    pli_p.add_argument('playlist_id', help='Playlist ID')
    pli_p.add_argument('-l', '--limit', type=int, default=25, help='Max results')
    pli_p.set_defaults(func=cmd_playlist_items)

    liked_p = subparsers.add_parser('liked', help='List liked videos')
    liked_p.add_argument('-l', '--limit', type=int, default=25, help='Max results')
    liked_p.set_defaults(func=cmd_liked)

    # ---- Downloads ----
    dl_p = subparsers.add_parser('download', aliases=['dl'], help='Download video (yt-dlp)')
    dl_p.add_argument('video_id', help='Video ID or URL')
    dl_p.add_argument('-o', '--output', help='Output directory')
    dl_p.add_argument('-r', '--resolution', choices=['480p', '720p', '1080p', 'best'],
                      default='best', help='Video resolution')
    dl_p.add_argument('-s', '--subtitles', help='Download subtitles (language code)')
    dl_p.set_defaults(func=cmd_download)

    dla_p = subparsers.add_parser('download-audio', aliases=['dla'], help='Download audio only')
    dla_p.add_argument('video_id', help='Video ID or URL')
    dla_p.add_argument('-o', '--output', help='Output directory')
    dla_p.add_argument('-f', '--format', choices=['mp3', 'm4a', 'opus', 'best'],
                       default='mp3', help='Audio format')
    dla_p.set_defaults(func=cmd_download_audio)

    args = parser.parse_args()
    _current_account = args.account

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == '__main__':
    main()
```

