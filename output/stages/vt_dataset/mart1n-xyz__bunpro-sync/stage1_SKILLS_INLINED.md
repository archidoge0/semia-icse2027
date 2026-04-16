---
name: bunpro-sync
description: Sync Bunpro Japanese grammar learning progress from the API to local storage for analysis and insights. Use when the user wants to backup their Bunpro progress, track grammar mastery, analyze review patterns, or monitor JLPT level progression. Works with the community-documented Bunpro Frontend API.
version: 1.0.0
metadata:
  openclaw:
    requires:
      env:
        - BUNPRO_FRONTEND_API_TOKEN
      bins:
        - python3
    primaryEnv: BUNPRO_FRONTEND_API_TOKEN
    emoji: 📚
    homepage: https://www.bunpro.jp
---

# Bunpro Sync

Sync your Bunpro grammar learning progress locally for analysis and insights.

**⚠️ Important:** This uses a community-documented API. The official Bunpro API Key from settings does NOT work - you need the Frontend API Token from your browser.

## Overview

This skill fetches your Japanese grammar progress from Bunpro and stores it in a local SQLite database. Track SRS stages, review forecasts, JLPT progress, and identify grammar leeches (items that keep falling back).

## API Keys: The Two Different Tokens

Bunpro has **two different API tokens** that serve different purposes:

### ❌ DO NOT USE: "Official" API Key (from Settings)

- Found at: `bunpro.jp/settings/account`
- Looks like: `d406663ff421af27c87caaa62eefdb7a` (32 hex characters)
- **Does NOT work** with the Frontend API endpoints this skill uses
- Returns 401 Unauthorized errors

### ✅ USE THIS: Frontend API Token (from Browser)

- Found in: Browser DevTools → Console or Application Storage
- Looks like: `eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...` (long JWT, 200+ chars)
- **This is what the skill requires**
- Expires periodically (you'll need to refresh it)

### How to Get the Frontend API Token

**Method 1: Console (Recommended)**
1. Go to [bunpro.jp](https://bunpro.jp) and log in
2. Press **F12** to open DevTools
3. Click the **Console** tab
4. Paste this JavaScript and press Enter:
   ```javascript
   Object.fromEntries(
     new URLSearchParams(
       document.cookie.replace(/; /g, '&')
     )
   ).frontend_api_token
   ```
5. Copy the long string that appears (starts with `eyJ`)

**Method 2: Local Storage**
1. Go to bunpro.jp and log in
2. Press F12 → **Application** tab (or **Storage** in Firefox)
3. In the left sidebar, expand **Local Storage** → **https://bunpro.jp**
4. Look for `token`, `authToken`, or `frontend_api_token`
5. Copy the value (starts with `eyJ`)

**Method 3: Network Tab**
1. Go to bunpro.jp and log in
2. Press F12 → **Network** tab
3. Refresh the page
4. Look for any API call (like `/user` or `/queue`)
5. Click it → **Headers** → **Request Headers**
6. Find `Authorization: Bearer eyJ...`
7. Copy the part after "Bearer "

**⚠️ Token Expiry:**
The Frontend API Token expires eventually (days/weeks). When you get 401 errors, repeat the steps above to get a fresh token.

## Quick Start

### Sync All Data

```bash
# Using environment variable (recommended)
export BUNPRO_FRONTEND_API_TOKEN="eyJ0eXAiOiJKV1Qi..."
python3 scripts/sync.py

# Or pass token directly (less secure)
python3 scripts/sync.py --token "eyJ0eXAiOiJKV1Qi..."

# Store in specific directory
python3 scripts/sync.py --data-dir ~/bunpro-data
```

### Sync Specific Data

```bash
# Only user info
python3 scripts/sync.py --user-only

# Only study queue
python3 scripts/sync.py --queue-only

# Only reviews
python3 scripts/sync.py --reviews-only
```

### Force Full Sync

```bash
python3 scripts/sync.py --full
```

## Database Schema

### `user`
Your account info including level, XP, buncoin, lifetime status.

### `grammar_points`
Grammar content including title, meaning, structure, JLPT level, unit/lesson.

### `reviews`
Your SRS progress on each grammar point (stage, next review, burned status).

### `study_queue`
Items scheduled for future review.

### `due_items`
Items currently available for review (includes `is_leech` flag).

### `user_stats`
Aggregated statistics (SRS overview, forecasts, JLPT progress, activity).

### `review_histories`
Review session history (last session, last 24h).

### `sync_meta`
Internal table tracking last sync timestamps.

## Common Queries

```sql
-- Grammar mastery by JLPT level
SELECT jlpt_level, COUNT(*) as total,
       SUM(CASE WHEN burned = 1 THEN 1 ELSE 0 END) as burned
FROM reviews r
JOIN grammar_points g ON r.grammar_point_id = g.id
GROUP BY jlpt_level;

-- Upcoming reviews
SELECT DATE(next_review) as day, COUNT(*)
FROM reviews
WHERE next_review > datetime('now')
GROUP BY day
ORDER BY day
LIMIT 7;

-- Grammar leeches
SELECT g.title, g.meaning, d.streak, r.srs_stage_string
FROM due_items d
JOIN grammar_points g ON d.reviewable_id = g.id
LEFT JOIN reviews r ON d.reviewable_id = r.reviewable_id
WHERE d.is_leech = 1
ORDER BY d.streak ASC;
```

## Query Tools

```bash
# Show SRS distribution
python3 scripts/queries.py srs

# Show upcoming review forecast
python3 scripts/queries.py forecast

# Show grammar mastery by JLPT level
python3 scripts/queries.py grammar --jlpt 5

# Show currently due reviews
python3 scripts/queries.py due

# Show grammar leeches
python3 scripts/queries.py leeches

# Show overall progress
python3 scripts/queries.py progress

# Show recent activity
python3 scripts/queries.py activity
```

## API Notes

- **Base URL:** `https://api.bunpro.jp/api/frontend`
- **Auth:** Bearer JWT token from browser (not settings API key)
- **Rate limits:** Unknown - be reasonable
- **Stability:** Community-documented, may change without notice
- **Permission:** Reverse-engineered with permission from Bunpro team

## Troubleshooting

**401 Unauthorized:**
- Token expired (get fresh one from browser)
- Using wrong token type (need Frontend API Token, not settings API key)
- Token format should be JWT (`eyJ0eXAi...`)

**500 Server Error:**
- Bunpro API may be down
- Endpoint may have changed
- Check [Bunpro Community API docs](https://github.com/cbullard-dev/bunpro-community-api)

**Empty data:**
- You're in vacation mode (check bunpro.jp)
- No reviews done yet
- Different endpoint structure than expected

## References

- [Bunpro Community API GitHub](https://github.com/cbullard-dev/bunpro-community-api)
- [Bunpro Community Forum API Discussion](https://community.bunpro.jp/t/bunpro-api-when/100574)
- [Postman Collection](https://www.postman.com/technical-meteorologist-63813544/bunpro-api/collection/a7eufz9/bunpro-frontend-api)
- `references/api-structure.md` - Full endpoint documentation

## Files

- `scripts/sync.py` - Main sync tool with CLI
- `scripts/queries.py` - Query helper with common reports
- `references/api-structure.md` - Bunpro API reference

## [Additional Markdown]

### references/api-structure.md

# Bunpro API Structure Reference

Community-documented API for Bunpro (reverse-engineered with permission).

**Base URL:** `https://api.bunpro.jp/api/frontend`

**Authentication:** Bearer token (JWT) from browser console/storage

## Authentication

The API requires a Bearer token obtained from the browser:

```bash
curl "https://api.bunpro.jp/api/frontend/user" \
  -H "Authorization: Bearer <token_from_browser>"
```

**To get token:**
1. Log into bunpro.jp
2. Open DevTools (F12)
3. Check Console for `FRONTEND_API_TOKEN`
4. Or check Network tab for `Authorization: Bearer` header on API calls
5. Or check Application → Local Storage

## Key Endpoints

### User

#### Get User
`GET /user`

Returns user profile:
```json
{
  "user": {
    "data": {
      "id": "12345",
      "type": "user",
      "attributes": {
        "id": 12345,
        "username": "NotARealUser",
        "level": 34,
        "xp": 64043,
        "is_lifetime": false,
        "buncoin": 10000,
        "created_at": "2025-06-16T22:34:42.092Z"
      }
    }
  }
}
```

#### Get User Furigana Settings
`GET /user/user_furigana`

#### Add Known Kanji
`POST /user/add_known_kanji`

Request body:
```json
{"kanji": "漢"}
```

#### Get Due Items
`GET /user/due`

Returns items available for review now:
```json
{
  "data": [
    {
      "id": "123",
      "type": "due_item",
      "attributes": {
        "reviewable_id": 456,
        "reviewable_type": "Grammar",
        "available_at": "2026-02-16T14:00:00Z",
        "is_leech": true,
        "streak": 3
      }
    }
  ]
}
```

#### Get Study Queue
`GET /user/queue`

Returns scheduled reviews:
```json
{
  "data": [
    {
      "id": "123",
      "type": "queue_item",
      "attributes": {
        "reviewable_id": 456,
        "reviewable_type": "Grammar",
        "available_at": "2026-02-16T15:00:00Z"
      }
    }
  ]
}
```

### Reviews

#### Get All Reviews
`GET /reviews?page=1&per_page=100`

Returns paginated list of your grammar reviews:
```json
{
  "data": [
    {
      "id": "123",
      "type": "review",
      "attributes": {
        "reviewable_id": 456,
        "reviewable_type": "Grammar",
        "grammar_point_id": 789,
        "srs_stage": 5,
        "srs_stage_string": "master",
        "next_review": "2026-02-16T20:00:00Z",
        "last_review": "2026-02-14T20:00:00Z",
        "burned": false,
        "created_at": "2025-06-16T22:34:42.092Z",
        "updated_at": "2026-02-14T20:00:00Z"
      }
    }
  ],
  "meta": {
    "total": 150
  }
}
```

#### Update Review
`POST /reviews/{reviewId}/update`

#### Add to Reviews
`PATCH /reviews/add_to_reviews`

### User Stats

#### Get Base Stats
`GET /user_stats/base_stats`

#### Get JLPT Progress
`GET /user_stats/jlpt_progress_mixed`

#### Get Daily Forecast
`GET /user_stats/forecast_daily`

Returns upcoming review counts by day:
```json
{
  "data": {
    "attributes": {
      "forecast": {
        "2026-02-16": 45,
        "2026-02-17": 32,
        "2026-02-18": 28
      }
    }
  }
}
```

#### Get Hourly Forecast
`GET /user_stats/forecast_hourly`

#### Get SRS Level Overview
`GET /user_stats/srs_level_overview`

Returns SRS distribution:
```json
{
  "data": {
    "attributes": {
      "srs_levels": {
        "apprentice": 25,
        "guru": 50,
        "master": 30,
        "enlightened": 20,
        "burned": 100
      },
      "burned_count": 100
    }
  }
}
```

#### Get Review Activity
`GET /user_stats/review_activity`

Returns daily review counts:
```json
{
  "data": {
    "attributes": {
      "activity": {
        "2026-02-15": {"total": 50, "correct": 45},
        "2026-02-14": {"total": 40, "correct": 38}
      }
    }
  }
}
```

#### Get SRS Level Details
`GET /user_stats/srs_level_details?level=expert&reviewable_type=Vocab&page=1`

#### Get SRS Self-Study Level Details
`GET /user_stats/srs_self_study_level_details?reviewable_type=Vocab&page=1`

#### Get SRS Ghost Level Details
`GET /user_stats/srs_ghost_level_details?reviewable_type=Vocab`

### Review Histories

#### Get Last Session
`GET /review_histories/last_session`

#### Get Last 24 Hours
`GET /review_histories/last_24_hours`

### Reviewables

#### Get Vocab
`GET /reviewables/vocab/{vocabSlugOrId}`

#### Get Prev/Next By Deck
`GET /reviewables/vocab/{vocabId}/prev_next_by_deck_id?deck_id=28`

### Search

#### Search
`POST /search/v1_1`

Request body:
```json
{"query": "string"}
```

### Settings

#### Update Settings
`PATCH /settings/update`

### Bookmarks

#### Add Bookmark
`POST /bookmarks`

#### Delete Bookmark
`DELETE /bookmarks/{bookmarkId}`

## Grammar Points

Note: The API structure for grammar points is still being documented. The `/reviews` endpoint includes `grammar_point_id` which can be cross-referenced.

## Data Types

### Reviewable Types
- `Grammar` - Grammar points
- `Vocab` - Vocabulary items

### SRS Stages
- `apprentice` - Learning (stages 1-4)
- `guru` - Passed (stages 5-6)
- `master` - Solid (stage 7)
- `enlightened` - Very solid (stage 8)
- `burned` - Complete (stage 9)

### JLPT Levels
- `N5` - Beginner
- `N4` - Elementary
- `N3` - Intermediate
- `N2` - Upper-intermediate
- `N1` - Advanced

## Important Notes

- **Unofficial API:** This is community-documented and may change
- **Token Source:** Must extract from browser, no official API key
- **Rate Limiting:** Unknown limits - be respectful
- **Permission:** Documented with permission from Bunpro team (see community forum)
- **Stability:** Bunpro may change endpoints without notice

## References

- [Bunpro Community API GitHub](https://github.com/cbullard-dev/bunpro-community-api)
- [Bunpro Community Forum API Discussion](https://community.bunpro.jp/t/bunpro-api-when/100574)
- [PyBunpro Documentation](https://patrickayoup.github.io/pybunpro/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mart1n-xyz",
  "slug": "bunpro-sync",
  "displayName": "Bunpro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771252698489,
    "commit": "https://github.com/openclaw/skills/commit/77d31792152370afa26ab1d12ccc2cba3caa75a2"
  },
  "history": []
}
```

### scripts/queries.py

```python
#!/usr/bin/env python3
"""
Bunpro Query Tool - Common reports and insights from synced data.
"""

import sqlite3
import json
import argparse
from pathlib import Path
from datetime import datetime, timezone

DB_FILENAME = "bunpro.db"


class BunproQueries:
    def __init__(self, data_dir: Path):
        self.db_path = data_dir / DB_FILENAME
        if not self.db_path.exists():
            raise FileNotFoundError(f"Database not found at {self.db_path}. Run sync.py first.")

    def _query(self, sql, params=()):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(sql, params)
        results = cursor.fetchall()
        conn.close()
        return results

    def show_srs_overview(self):
        """Show SRS level distribution."""
        # Load from stats table
        rows = self._query('''
            SELECT data FROM user_stats WHERE stat_type = 'srs_overview'
        ''')
        
        if not rows:
            print("No SRS overview data found. Run sync with stats.")
            return
        
        data = json.loads(rows[0]['data'])
        stats_data = data.get('data', {}).get('attributes', {})
        
        print("=== SRS LEVEL DISTRIBUTION ===")
        print()
        
        srs_levels = stats_data.get('srs_levels', {})
        total = sum(srs_levels.values()) if srs_levels else 0
        
        if srs_levels:
            print(f"{'SRS Level':<15} {'Count':>8} {'Percentage':>12}")
            print("-" * 40)
            for level, count in sorted(srs_levels.items()):
                pct = (count / total * 100) if total else 0
                print(f"{level:<15} {count:>8} {pct:>11.1f}%")
        
        print()
        print(f"Total reviews: {total}")
        print(f"Burned items: {stats_data.get('burned_count', 0)}")
        print()

    def show_review_forecast(self):
        """Show upcoming review forecast."""
        rows = self._query('''
            SELECT data FROM user_stats WHERE stat_type = 'forecast_daily'
        ''')
        
        if not rows:
            # Fallback: calculate from reviews table
            rows = self._query('''
                SELECT DATE(next_review) as day, COUNT(*) as count
                FROM reviews
                WHERE next_review IS NOT NULL
                  AND next_review > datetime('now')
                GROUP BY DATE(next_review)
                ORDER BY day
                LIMIT 7
            ''')
            
            if rows:
                print("=== UPCOMING REVIEWS (from review data) ===")
                print()
                print(f"{'Date':<12} {'Reviews':>8}")
                print("-" * 25)
                for row in rows:
                    print(f"{row['day']:<12} {row['count']:>8}")
            else:
                print("No forecast data available.")
            return
        
        data = json.loads(rows[0]['data'])
        forecast = data.get('data', {}).get('attributes', {}).get('forecast', {})
        
        print("=== DAILY REVIEW FORECAST ===")
        print()
        print(f"{'Date':<12} {'Reviews':>8}")
        print("-" * 25)
        for date, count in sorted(forecast.items())[:7]:
            print(f"{date:<12} {count:>8}")
        print()

    def show_grammar_mastery(self, jlpt_level=None):
        """Show grammar mastery by JLPT level."""
        where_clause = ""
        params = ()
        if jlpt_level:
            where_clause = "WHERE g.jlpt_level = ?"
            params = (jlpt_level,)
        
        rows = self._query(f'''
            SELECT 
                g.jlpt_level,
                g.title,
                g.meaning,
                r.srs_stage_string,
                r.burned,
                r.next_review
            FROM grammar_points g
            LEFT JOIN reviews r ON g.id = r.grammar_point_id
            {where_clause}
            ORDER BY g.jlpt_level, r.srs_stage DESC
            LIMIT 20
        ''', params)
        
        if not rows:
            print("No grammar mastery data found. Sync reviews and grammar points.")
            return
        
        level_str = f" (JLPT N{jlpt_level})" if jlpt_level else ""
        print(f"=== GRAMMAR MASTERY{level_str} ===")
        print()
        
        for row in rows:
            burned_mark = "✓" if row['burned'] else ""
            next_review = row['next_review'][:10] if row['next_review'] else "N/A"
            print(f"{row['title']:<20} {row['meaning']:<30} {row['srs_stage_string'] or 'New':<10} {burned_mark}")
        
        print()

    def show_due_reviews(self):
        """Show currently due reviews."""
        rows = self._query('''
            SELECT 
                d.reviewable_id,
                d.reviewable_type,
                d.streak,
                d.is_leech,
                g.title,
                g.meaning
            FROM due_items d
            LEFT JOIN grammar_points g ON d.reviewable_id = g.id
            ORDER BY d.streak DESC
        ''')
        
        if not rows:
            print("No due items found. Either nothing is due or sync due_items.")
            return
        
        print(f"=== DUE REVIEWS ({len(rows)} items) ===")
        print()
        print(f"{'Grammar':<25} {'Type':<10} {'Streak':>8} {'Leech':<8}")
        print("-" * 60)
        
        for row in rows:
            title = row['title'] or f"ID:{row['reviewable_id']}"
            leech_mark = "🔴" if row['is_leech'] else ""
            print(f"{title:<25} {row['reviewable_type']:<10} {row['streak'] or 0:>8} {leech_mark:<8}")
        
        print()

    def show_leeches(self, limit=15):
        """Show grammar leeches (is_leech flag)."""
        rows = self._query('''
            SELECT 
                d.reviewable_id,
                d.reviewable_type,
                d.streak,
                g.title,
                g.meaning,
                g.jlpt_level,
                r.srs_stage_string
            FROM due_items d
            LEFT JOIN grammar_points g ON d.reviewable_id = g.id
            LEFT JOIN reviews r ON d.reviewable_id = r.reviewable_id
            WHERE d.is_leech = 1
            ORDER BY d.streak ASC
            LIMIT ?
        ''', (limit,))
        
        if not rows:
            print("No leeches found. Great job!")
            return
        
        print(f"=== TOP {limit} GRAMMAR LEECHES ===")
        print()
        print("These grammar points keep falling back - they need extra attention:")
        print()
        
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row['title']} ({row['meaning']})")
            print(f"   Level: N{row['jlpt_level'] or '?'} | Streak: {row['streak'] or 0} | SRS: {row['srs_stage_string'] or 'New'}")
            print()

    def show_user_progress(self):
        """Show overall user progress."""
        user_rows = self._query('SELECT * FROM user LIMIT 1')
        if not user_rows:
            print("No user data found.")
            return
        
        user = dict(user_rows[0])
        
        # Get review counts
        review_counts = self._query('''
            SELECT 
                COUNT(*) as total,
                SUM(CASE WHEN burned = 1 THEN 1 ELSE 0 END) as burned,
                SUM(CASE WHEN srs_stage >= 5 THEN 1 ELSE 0 END) as guru_plus
            FROM reviews
        ''')[0]
        
        # Get due count
        due_count = self._query('SELECT COUNT(*) as c FROM due_items')[0]['c']
        
        print("=== BUNPRO PROGRESS ===")
        print()
        print(f"User: {user['username']}")
        print(f"Level: {user['level']}")
        print(f"XP: {user['xp']:,}")
        print(f"Buncoin: {user['buncoin']:,}")
        print(f"Lifetime: {'Yes' if user['is_lifetime'] else 'No'}")
        print()
        print(f"Grammar Reviews: {review_counts['total']}")
        print(f"  • Burned: {review_counts['burned']}")
        print(f"  • Guru+: {review_counts['guru_plus']}")
        print(f"  • Due now: {due_count}")
        print()

    def show_review_activity(self):
        """Show recent review activity."""
        rows = self._query('''
            SELECT data FROM user_stats WHERE stat_type = 'review_activity'
        ''')
        
        if not rows:
            print("No review activity data found.")
            return
        
        data = json.loads(rows[0]['data'])
        activity = data.get('data', {}).get('attributes', {}).get('activity', {})
        
        print("=== RECENT REVIEW ACTIVITY ===")
        print()
        print(f"{'Date':<12} {'Reviews':>8} {'Correct':>8} {'Accuracy':>10}")
        print("-" * 45)
        
        for date, stats in sorted(activity.items(), reverse=True)[:14]:  # Last 14 days
            total = stats.get('total', 0)
            correct = stats.get('correct', 0)
            accuracy = (correct / total * 100) if total else 0
            print(f"{date:<12} {total:>8} {correct:>8} {accuracy:>9.1f}%")
        
        print()


def main():
    parser = argparse.ArgumentParser(description="Query Bunpro synced data")
    parser.add_argument("--data-dir", "-d", default=".", help="Directory with bunpro.db")
    
    subparsers = parser.add_subparsers(dest="command", help="Available queries")
    
    # srs
    subparsers.add_parser("srs", help="Show SRS level distribution")
    
    # forecast
    subparsers.add_parser("forecast", help="Show upcoming review forecast")
    
    # grammar
    grammar_parser = subparsers.add_parser("grammar", help="Show grammar mastery")
    grammar_parser.add_argument("--jlpt", type=int, choices=[5, 4, 3, 2, 1], help="Filter by JLPT level")
    
    # due
    subparsers.add_parser("due", help="Show currently due reviews")
    
    # leeches
    leeches_parser = subparsers.add_parser("leeches", help="Show grammar leeches")
    leeches_parser.add_argument("--limit", "-n", type=int, default=15)
    
    # progress
    subparsers.add_parser("progress", help="Show overall user progress")
    
    # activity
    subparsers.add_parser("activity", help="Show recent review activity")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    queries = BunproQueries(Path(args.data_dir))
    
    if args.command == "srs":
        queries.show_srs_overview()
    elif args.command == "forecast":
        queries.show_review_forecast()
    elif args.command == "grammar":
        queries.show_grammar_mastery(args.jlpt)
    elif args.command == "due":
        queries.show_due_reviews()
    elif args.command == "leeches":
        queries.show_leeches(args.limit)
    elif args.command == "progress":
        queries.show_user_progress()
    elif args.command == "activity":
        queries.show_review_activity()


if __name__ == "__main__":
    main()
```

### scripts/sync.py

```python
#!/usr/bin/env python3
"""
Bunpro Grammar Sync Tool
Fetches Japanese grammar progress from Bunpro API and stores locally for analysis.
Uses the community-documented API at api.bunpro.jp/api/frontend
"""

import os
import sys
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional
import argparse

import requests

API_BASE = "https://api.bunpro.jp/api/frontend"
DB_FILENAME = "bunpro.db"


class BunproSync:
    def __init__(self, api_token: str, data_dir: Optional[Path] = None):
        self.api_token = api_token
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        self.data_dir = data_dir or Path.cwd()
        self.db_path = self.data_dir / DB_FILENAME
        self._init_db()

    def _init_db(self):
        """Initialize SQLite database with required tables."""
        self.data_dir.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # User info
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user (
                id INTEGER PRIMARY KEY,
                username TEXT,
                level INTEGER,
                xp INTEGER,
                is_lifetime INTEGER,
                buncoin INTEGER,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Grammar points (the learning content)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS grammar_points (
                id INTEGER PRIMARY KEY,
                title TEXT,
                meaning TEXT,
                structure TEXT,
                caution TEXT,
                level TEXT,
                jlpt_level TEXT,
                unit TEXT,
                lesson INTEGER,
                grammar TEXT,
                casual TEXT,
                spoken TEXT,
                nuance TEXT,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Reviews (SRS progress on grammar)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY,
                reviewable_id INTEGER,
                reviewable_type TEXT,
                grammar_point_id INTEGER,
                srs_stage INTEGER,
                srs_stage_string TEXT,
                next_review TEXT,
                last_review TEXT,
                burned INTEGER,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Study queue (due items)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS study_queue (
                id INTEGER PRIMARY KEY,
                reviewable_id INTEGER,
                reviewable_type TEXT,
                available_at TEXT
            )
        """)

        # Due items (immediate reviews)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS due_items (
                id INTEGER PRIMARY KEY,
                reviewable_id INTEGER,
                reviewable_type TEXT,
                available_at TEXT,
                is_leech INTEGER,
                streak INTEGER
            )
        """)

        # User stats
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_stats (
                stat_type TEXT PRIMARY KEY,
                data TEXT,
                updated_at TEXT
            )
        """)

        # Review history
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS review_histories (
                id INTEGER PRIMARY KEY,
                session_type TEXT,
                started_at TEXT,
                ended_at TEXT,
                total_reviews INTEGER,
                correct_reviews INTEGER,
                created_at TEXT
            )
        """)

        # Sync metadata
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sync_meta (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at TEXT
            )
        """)

        conn.commit()
        conn.close()

    def _get(self, endpoint: str, params: Optional[dict] = None) -> dict:
        """Make GET request to Bunpro API."""
        url = f"{API_BASE}{endpoint}"
        response = requests.get(url, headers=self.headers, params=params or {}, timeout=30)
        response.raise_for_status()
        return response.json()

    def sync_user(self) -> dict:
        """Sync user data."""
        data = self._get("/user")
        
        # Extract user from nested structure
        user_data = data.get("user", {}).get("data", {}).get("attributes", {})
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM user")
        cursor.execute("""
            INSERT INTO user (id, username, level, xp, is_lifetime, buncoin, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user_data.get("id"),
            user_data.get("username"),
            user_data.get("level"),
            user_data.get("xp"),
            int(user_data.get("is_lifetime", False)),
            user_data.get("buncoin"),
            user_data.get("created_at"),
            datetime.now(timezone.utc).isoformat()
        ))
        conn.commit()
        conn.close()
        
        return data

    def sync_queue(self) -> int:
        """Sync study queue (items due for review)."""
        data = self._get("/user/queue")
        queue_items = data.get("data", [])

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM study_queue")
        
        for item in queue_items:
            attrs = item.get("attributes", {})
            cursor.execute("""
                INSERT INTO study_queue (id, reviewable_id, reviewable_type, available_at)
                VALUES (?, ?, ?, ?)
            """, (
                item.get("id"),
                attrs.get("reviewable_id"),
                attrs.get("reviewable_type"),
                attrs.get("available_at")
            ))
        
        conn.commit()
        conn.close()
        return len(queue_items)

    def sync_due_items(self) -> int:
        """Sync due items (immediate reviews)."""
        data = self._get("/user/due")
        due_items = data.get("data", [])

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM due_items")
        
        for item in due_items:
            attrs = item.get("attributes", {})
            cursor.execute("""
                INSERT INTO due_items (id, reviewable_id, reviewable_type, available_at, is_leech, streak)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                attrs.get("reviewable_id"),
                attrs.get("reviewable_type"),
                attrs.get("available_at"),
                int(attrs.get("is_leech", False)),
                attrs.get("streak")
            ))
        
        conn.commit()
        conn.close()
        return len(due_items)

    def sync_reviews(self, page: int = 1, per_page: int = 100) -> int:
        """Sync all grammar reviews with pagination."""
        all_reviews = []
        current_page = page
        
        while True:
            data = self._get("/reviews", {"page": current_page, "per_page": per_page})
            reviews = data.get("data", [])
            
            if not reviews:
                break
                
            all_reviews.extend(reviews)
            
            # Check if there are more pages
            total = data.get("meta", {}).get("total", 0)
            if len(all_reviews) >= total or len(reviews) < per_page:
                break
                
            current_page += 1

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM reviews")
        
        for item in all_reviews:
            attrs = item.get("attributes", {})
            cursor.execute("""
                INSERT INTO reviews 
                (id, reviewable_id, reviewable_type, grammar_point_id, srs_stage, srs_stage_string,
                 next_review, last_review, burned, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                attrs.get("reviewable_id"),
                attrs.get("reviewable_type"),
                attrs.get("grammar_point_id"),
                attrs.get("srs_stage"),
                attrs.get("srs_stage_string"),
                attrs.get("next_review"),
                attrs.get("last_review"),
                int(attrs.get("burned", False)),
                attrs.get("created_at"),
                attrs.get("updated_at")
            ))
        
        conn.commit()
        conn.close()
        return len(all_reviews)

    def sync_user_stats(self) -> dict:
        """Sync various user statistics."""
        stat_endpoints = {
            "base_stats": "/user_stats/base_stats",
            "jlpt_progress": "/user_stats/jlpt_progress_mixed",
            "forecast_daily": "/user_stats/forecast_daily",
            "forecast_hourly": "/user_stats/forecast_hourly",
            "srs_overview": "/user_stats/srs_level_overview",
            "review_activity": "/user_stats/review_activity"
        }
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        results = {}
        for stat_name, endpoint in stat_endpoints.items():
            try:
                data = self._get(endpoint)
                cursor.execute("""
                    INSERT OR REPLACE INTO user_stats (stat_type, data, updated_at)
                    VALUES (?, ?, ?)
                """, (
                    stat_name,
                    json.dumps(data),
                    datetime.now(timezone.utc).isoformat()
                ))
                results[stat_name] = len(json.dumps(data))
            except Exception as e:
                print(f"Warning: Could not sync {stat_name}: {e}")
                results[stat_name] = 0
        
        conn.commit()
        conn.close()
        return results

    def sync_review_histories(self) -> dict:
        """Sync review session history."""
        results = {}
        
        try:
            # Last session
            data = self._get("/review_histories/last_session")
            results["last_session"] = data
        except Exception as e:
            print(f"Warning: Could not sync last session: {e}")
        
        try:
            # Last 24 hours
            data = self._get("/review_histories/last_24_hours")
            results["last_24h"] = data
        except Exception as e:
            print(f"Warning: Could not sync last 24h: {e}")
        
        return results

    def sync_all(self, full_sync: bool = False) -> dict:
        """Sync all Bunpro data."""
        results = {}

        print("Syncing user data...")
        try:
            results["user"] = self.sync_user()
        except Exception as e:
            print(f"Error syncing user: {e}")
            results["user"] = None

        print("Syncing study queue...")
        try:
            results["queue"] = self.sync_queue()
        except Exception as e:
            print(f"Error syncing queue: {e}")
            results["queue"] = 0

        print("Syncing due items...")
        try:
            results["due"] = self.sync_due_items()
        except Exception as e:
            print(f"Error syncing due: {e}")
            results["due"] = 0

        print("Syncing reviews...")
        try:
            results["reviews"] = self.sync_reviews()
        except Exception as e:
            print(f"Error syncing reviews: {e}")
            results["reviews"] = 0

        print("Syncing user stats...")
        try:
            results["stats"] = self.sync_user_stats()
        except Exception as e:
            print(f"Error syncing stats: {e}")
            results["stats"] = {}

        print("Syncing review histories...")
        try:
            results["histories"] = self.sync_review_histories()
        except Exception as e:
            print(f"Error syncing histories: {e}")
            results["histories"] = {}

        return results


def main():
    parser = argparse.ArgumentParser(description="Sync Bunpro grammar progress data")
    parser.add_argument("--token", "-t", help="Bunpro Frontend API token (or set BUNPRO_API_TOKEN env var)")
    parser.add_argument("--data-dir", "-d", help="Directory to store data (default: current directory)")
    parser.add_argument("--full", "-f", action="store_true", help="Force full sync")
    parser.add_argument("--user-only", action="store_true", help="Sync only user data")
    parser.add_argument("--queue-only", action="store_true", help="Sync only study queue")
    parser.add_argument("--reviews-only", action="store_true", help="Sync only reviews")
    parser.add_argument("--stats", "-s", action="store_true", help="Show stats after sync")

    args = parser.parse_args()

    token = args.token or os.environ.get("BUNPRO_API_TOKEN")
    if not token:
        print("Error: Bunpro API token required. Provide via --token or BUNPRO_API_TOKEN env var.")
        print("\nTo get your token:")
        print("1. Go to bunpro.jp and log in")
        print("2. Open browser DevTools (F12) → Console")
        print("3. Look for FRONTEND_API_TOKEN or check Application/Local Storage")
        print("4. The token is in the Authorization: Bearer header of API calls")
        sys.exit(1)

    data_dir = Path(args.data_dir) if args.data_dir else None

    sync = BunproSync(token, data_dir)

    if args.user_only:
        try:
            result = sync.sync_user()
            user = result.get("user", {}).get("data", {}).get("attributes", {})
            print(f"User synced: {user.get('username', 'unknown')} (Level {user.get('level', '?')})")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    elif args.queue_only:
        try:
            count = sync.sync_queue()
            print(f"Synced {count} queue items")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    elif args.reviews_only:
        try:
            count = sync.sync_reviews()
            print(f"Synced {count} reviews")
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        try:
            results = sync.sync_all(args.full)
            print("\nSync complete:")
            
            if results.get("user"):
                user = results["user"].get("user", {}).get("data", {}).get("attributes", {})
                print(f"  User: {user.get('username', 'unknown')} (Level {user.get('level', '?')})")
            
            print(f"  Queue: {results.get('queue', 0)} items")
            print(f"  Due: {results.get('due', 0)} items")
            print(f"  Reviews: {results.get('reviews', 0)} records")
            
            if results.get("stats"):
                print(f"  Stats: {len(results['stats'])} categories")
        except Exception as e:
            print(f"Error during sync: {e}")
            sys.exit(1)

    if args.stats:
        print("\nDatabase stats:")
        conn = sqlite3.connect(sync.db_path)
        cursor = conn.cursor()
        tables = ["user", "grammar_points", "reviews", "study_queue", "due_items", "user_stats", "review_histories"]
        for table in tables:
            try:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"  {table}: {count} rows")
            except sqlite3.OperationalError:
                print(f"  {table}: table not found")
        conn.close()


if __name__ == "__main__":
    main()
```

