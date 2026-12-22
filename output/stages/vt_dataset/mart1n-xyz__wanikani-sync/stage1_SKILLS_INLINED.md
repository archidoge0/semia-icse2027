---
name: wanikani-sync
description: Sync WaniKani Japanese learning progress data from the API to local storage for analysis and insights. Use when the user wants to backup their WaniKani progress, generate statistics about their learning, analyze review patterns, track level progression, or access their WaniKani data offline. Handles incremental sync to minimize API calls and stores data in SQLite for easy querying.
version: 1.0.0
metadata:
  openclaw:
    requires:
      env:
        - WANIKANI_API_TOKEN
      bins:
        - python3
    primaryEnv: WANIKANI_API_TOKEN
    emoji: 🈴
    homepage: https://www.wanikani.com
---

# WaniKani Sync

Sync your WaniKani progress data locally for analysis and insights generation.

## Overview

This skill provides tools to fetch your WaniKani learning progress via the API and store it locally in SQLite. Once synced, you (or other services) can query the data to generate statistics, track learning patterns, visualize progress, and more.

## Getting Your API Token

1. Log into [WaniKani](https://www.wanikani.com)
2. Go to [Settings → API Tokens](https://www.wanikani.com/settings/personal_access_tokens)
3. Generate a new token (or use existing one)
4. Copy the token (looks like a long alphanumeric string)

**Security Note:** Keep your token private. Never commit it to git or share it publicly.

## Quick Start

### Sync All Data

```bash
# Using environment variable (recommended)
export WANIKANI_API_TOKEN="your-token-here"
python3 scripts/sync.py

# Or pass token directly (less secure)
python3 scripts/sync.py --token "your-token-here"

# Store in specific directory
python3 scripts/sync.py --data-dir ~/wanikani-data
```

### Sync Specific Data

```bash
# Only user info
python3 scripts/sync.py --user-only

# Only assignments (your progress on subjects)
python3 scripts/sync.py --assignments-only

# Only reviews
python3 scripts/sync.py --reviews-only
```

### Force Full Sync

By default, the script does incremental sync (only fetching data updated since last sync). To force a full refresh:

```bash
python3 scripts/sync.py --full
```

## Database Schema

The sync creates a `wanikani.db` SQLite database with these tables:

### `user`
Your account info including level, subscription status, and start date.

### `assignments`
Your progress on each subject (radicals, kanji, vocabulary). Tracks SRS stage, unlock/start/pass/burn timestamps.

### `level_progressions`
Your journey through WaniKani levels with unlock/start/pass/completion timestamps.

### `reviews`
Your review history with correctness counts and SRS stage changes.

### `review_statistics`
Aggregated statistics per subject (correct/incorrect counts, streaks, percentages).

### `resets`
Account reset history.

### `subjects`
The actual learning content (kanji, vocabulary, radicals) with characters, meanings, readings, and mnemonics.

**Sync subjects with:**
```bash
# Sync all subjects (can be large!)
python3 scripts/sync.py --subjects-only

# Sync only specific levels (recommended)
python3 scripts/sync.py --with-subjects --subject-levels 1,2,3,4,5

# Include subjects in full sync
python3 scripts/sync.py --with-subjects
```

### `sync_meta`
Internal table tracking last sync timestamps for incremental updates.

## Common Queries

```sql
-- Current SRS stage distribution
SELECT srs_stage, COUNT(*) FROM assignments GROUP BY srs_stage;

-- Items burned per level
SELECT level, COUNT(*) FROM assignments WHERE burned_at IS NOT NULL GROUP BY level;

-- Average accuracy by subject type
SELECT subject_type, AVG(percentage_correct) FROM review_statistics GROUP BY subject_type;

-- Reviews done in last 7 days
SELECT DATE(created_at) as day, COUNT(*) FROM reviews
WHERE created_at > datetime('now', '-7 days') GROUP BY day;

-- Time spent at each level
SELECT level, started_at, passed_at,
       CASE WHEN passed_at IS NOT NULL
            THEN julianday(passed_at) - julianday(started_at)
            ELSE NULL END as days_to_pass
FROM level_progressions WHERE started_at IS NOT NULL;

-- Most problematic items (with subject characters)
SELECT 
    s.characters,
    s.object as type,
    rs.meaning_incorrect + rs.reading_incorrect as fails,
    rs.percentage_correct as accuracy
FROM review_statistics rs
JOIN subjects s ON rs.subject_id = s.id
WHERE rs.percentage_correct < 75
ORDER BY fails DESC
LIMIT 20;

-- Current leeches (Apprentice stage, failing often, with kanji)
SELECT 
    s.characters,
    s.object as type,
    a.srs_stage,
    rs.meaning_incorrect + rs.reading_incorrect as total_fails,
    rs.percentage_correct
FROM review_statistics rs
JOIN assignments a ON rs.subject_id = a.subject_id
JOIN subjects s ON rs.subject_id = s.id
WHERE a.srs_stage BETWEEN 1 AND 4
  AND rs.percentage_correct < 80
ORDER BY total_fails DESC
LIMIT 15;
```

## API Notes

- Rate limit: 60 requests/minute
- All API requests use the v2 revision `20170710`
- Incremental sync uses `updated_after` filter to minimize API calls
- See `references/api-structure.md` for complete endpoint documentation

## Query Tools

After syncing, use the query helper for common reports:

```bash
# Show your worst leeches (items that keep falling back)
python3 scripts/queries.py leeches

# Show SRS distribution (Apprentice/Guru/Master/etc counts)
python3 scripts/queries.py srs

# Show level progression timeline
python3 scripts/queries.py levels

# Show critical items at risk of falling back
python3 scripts/queries.py critical

# Show accuracy by subject type
python3 scripts/queries.py accuracy
```

See `references/example-queries.sql` for raw SQL you can run directly on the database.

## Files

- `scripts/sync.py` - Main sync tool with CLI
- `scripts/queries.py` - Query helper with common reports
- `references/api-structure.md` - WaniKani API reference
- `references/example-queries.sql` - SQL query examples

## [Additional Markdown]

### references/api-structure.md

# WaniKani API Structure Reference

Quick reference for working with WaniKani API v2 (revision 20170710).

## Authentication

```bash
curl "https://api.wanikani.com/v2/user" \
  -H "Authorization: Bearer <token>" \
  -H "Wanikani-Revision: 20170710"
```

## Key Endpoints

### User
`GET /user`

Returns user profile including:
- `id`, `username`, `level`
- `subscription`: max_level_granted, active, type, period_ends_at
- `started_at`: when they began WaniKani

### Assignments
`GET /assignments`

User progress on subjects. Key fields:
- `subject_id`, `subject_type` (radical/kanji/vocabulary/kana_vocabulary)
- `srs_stage` (0-9: locked→apprentice→guru→master→enlightened→burned)
- `unlocked_at`, `started_at`, `passed_at`, `burned_at`
- `available_at`: next review time

Filters: `updated_after`, `srs_stages`, `subject_types`, `levels`, `started`, `passed`, `burned`

### Level Progressions
`GET /level_progressions`

Tracks level unlock/start/pass/completion:
- `level` (1-60)
- `unlocked_at`, `started_at`, `passed_at`, `completed_at`, `abandoned_at`

### Reviews
`GET /reviews`

Individual review records:
- `assignment_id`, `subject_id`
- `starting_srs_stage`, `ending_srs_stage`
- `incorrect_meaning_answers`, `incorrect_reading_answers`
- `created_at`

Max 1000 per page (vs 500 for other endpoints).

### Review Statistics
`GET /review_statistics`

Aggregated per-subject statistics:
- `subject_id`, `subject_type`
- `meaning_correct`, `meaning_incorrect`, `meaning_current_streak`, `meaning_max_streak`
- `reading_correct`, `reading_incorrect`, `reading_current_streak`, `reading_max_streak`
- `percentage_correct`

### Resets
`GET /resets`

Account reset history:
- `original_level`, `target_level`
- `confirmed_at`, `created_at`

## Response Structure

### Collection Response
```json
{
  "object": "collection",
  "url": "...",
  "pages": {
    "per_page": 500,
    "next_url": "...",
    "previous_url": null
  },
  "total_count": 1600,
  "data_updated_at": "...",
  "data": [...]
}
```

### Resource Response
```json
{
  "id": 123,
  "object": "assignment",
  "url": "...",
  "data_updated_at": "...",
  "data": {...}
}
```

## Pagination

Cursor-based using `page_after_id` or `page_before_id`:
- Collections return `pages.next_url` when more data exists
- Extract `page_after_id` from URL to continue

## Incremental Sync

Use `updated_after` filter (ISO8601 timestamp) to fetch only changed records:
```
GET /assignments?updated_after=2024-01-15T10:30:00.000000Z
```

## SRS Stages

| Stage | Name | Description |
|-------|------|-------------|
| 0 | Locked | Not available yet |
| 1 | Apprentice I | Just started lessons |
| 2 | Apprentice II | First review correct |
| 3 | Apprentice III | |
| 4 | Apprentice IV | |
| 5 | Guru I | Passed - unlocks new items |
| 6 | Guru II | |
| 7 | Master | |
| 8 | Enlightened | |
| 9 | Burned | Complete - no more reviews |

## Subject Types

- `radical`: Visual building blocks
- `kanji`: Characters with readings
- `vocabulary`: Words using kanji
- `kana_vocabulary`: Words using only kana

## Rate Limits

- 60 requests per minute
- Headers include: `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`

## Error Codes

- 401: Unauthorized (bad token)
- 429: Rate limit exceeded
- 304: Not Modified (for conditional requests with If-Modified-Since/If-None-Match)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mart1n-xyz",
  "slug": "wanikani-sync",
  "displayName": "Wanikani",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771252646900,
    "commit": "https://github.com/openclaw/skills/commit/914f72ff7dad50b6fe45c15570a6932eb8258418"
  },
  "history": []
}
```

### references/example-queries.sql

```sql
-- WaniKani Example Queries
-- Run these in your SQLite client after syncing data

-- ============================================
-- BASIC LOOKUPS
-- ============================================

-- Find a specific kanji by character
SELECT s.characters, s.level, json_extract(s.meanings, '$[0]'), json_extract(s.readings, '$[0]')
FROM subjects s
WHERE s.object = 'kanji' AND s.characters = '来';

-- Look up all kanji in a specific level
SELECT characters, json_extract(meanings, '$[0]') as meaning, json_extract(readings, '$[0]') as reading
FROM subjects
WHERE object = 'kanji' AND level = 5
ORDER BY characters;

-- ============================================
-- PROGRESS STATISTICS
-- ============================================

-- SRS stage distribution with percentages
SELECT 
    srs_stage,
    CASE srs_stage
        WHEN 0 THEN 'Locked'
        WHEN 1 THEN 'Apprentice I'
        WHEN 2 THEN 'Apprentice II'
        WHEN 3 THEN 'Apprentice III'
        WHEN 4 THEN 'Apprentice IV'
        WHEN 5 THEN 'Guru I'
        WHEN 6 THEN 'Guru II'
        WHEN 7 THEN 'Master'
        WHEN 8 THEN 'Enlightened'
        WHEN 9 THEN 'Burned'
    END as stage_name,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM assignments), 1) as percentage
FROM assignments
GROUP BY srs_stage
ORDER BY srs_stage;

-- Burned items by level
SELECT 
    s.level,
    COUNT(*) as burned_count
FROM assignments a
JOIN subjects s ON a.subject_id = s.id
WHERE a.burned_at IS NOT NULL
GROUP BY s.level
ORDER BY s.level;

-- Items available for review now (or in next 24 hours)
SELECT s.characters, s.level, a.available_at
FROM assignments a
JOIN subjects s ON a.subject_id = s.id
WHERE a.available_at <= datetime('now', '+1 day')
  AND a.burned_at IS NULL
  AND a.srs_stage > 0
ORDER BY a.available_at
LIMIT 20;

-- ============================================
-- LEECHES & PROBLEMATIC ITEMS
-- ============================================

-- Basic leech detection: items with <75% accuracy
SELECT 
    s.characters,
    s.object as type,
    json_extract(s.meanings, '$[0]') as meaning,
    json_extract(s.readings, '$[0]') as reading,
    rs.percentage_correct as accuracy,
    rs.meaning_incorrect + rs.reading_incorrect as total_fails
FROM review_statistics rs
JOIN subjects s ON rs.subject_id = s.id
WHERE rs.percentage_correct < 75
ORDER BY rs.percentage_correct ASC, total_fails DESC
LIMIT 20;

-- Current leeches: Apprentice stage with high failure count
SELECT 
    s.characters,
    json_extract(s.meanings, '$[0]') as meaning,
    json_extract(s.readings, '$[0]') as reading,
    a.srs_stage,
    rs.meaning_incorrect + rs.reading_incorrect as fails,
    rs.percentage_correct as accuracy
FROM review_statistics rs
JOIN assignments a ON rs.subject_id = a.subject_id
JOIN subjects s ON rs.subject_id = s.id
WHERE a.srs_stage BETWEEN 1 AND 4  -- Apprentice
  AND (rs.meaning_incorrect + rs.reading_incorrect) >= 5
ORDER BY fails DESC, accuracy ASC
LIMIT 15;

-- Items with weak reading streaks (about to drop)
SELECT 
    s.characters,
    json_extract(s.meanings, '$[0]') as meaning,
    json_extract(s.readings, '$[0]') as reading,
    a.srs_stage,
    rs.reading_current_streak,
    rs.reading_max_streak,
    rs.percentage_correct
FROM review_statistics rs
JOIN assignments a ON rs.subject_id = a.subject_id
JOIN subjects s ON rs.subject_id = s.id
WHERE s.object IN ('kanji', 'vocabulary')
  AND rs.reading_current_streak <= 2
  AND a.srs_stage > 2
ORDER BY a.srs_stage DESC, rs.percentage_correct ASC
LIMIT 15;

-- Critical items: High SRS stage but weak streaks (risk of falling back)
SELECT 
    s.characters,
    json_extract(s.meanings, '$[0]') as meaning,
    CASE a.srs_stage
        WHEN 5 THEN 'Guru I'
        WHEN 6 THEN 'Guru II'
        WHEN 7 THEN 'Master'
        WHEN 8 THEN 'Enlightened'
    END as stage,
    rs.reading_current_streak,
    rs.meaning_current_streak,
    rs.percentage_correct,
    a.available_at
FROM review_statistics rs
JOIN assignments a ON rs.subject_id = a.subject_id
JOIN subjects s ON rs.subject_id = s.id
WHERE a.srs_stage BETWEEN 5 AND 8
  AND (rs.reading_current_streak <= 2 OR rs.meaning_current_streak <= 2)
ORDER BY a.srs_stage DESC, rs.percentage_correct ASC;

-- ============================================
-- ACCURACY ANALYSIS
-- ============================================

-- Accuracy by subject type
SELECT 
    subject_type,
    COUNT(*) as count,
    ROUND(AVG(percentage_correct), 1) as avg_accuracy,
    ROUND(MIN(percentage_correct), 1) as worst_accuracy,
    ROUND(MAX(percentage_correct), 1) as best_accuracy
FROM review_statistics
GROUP BY subject_type;

-- Accuracy by WaniKani level
SELECT 
    s.level,
    COUNT(*) as items,
    ROUND(AVG(rs.percentage_correct), 1) as avg_accuracy,
    ROUND(MIN(rs.percentage_correct), 1) as min_accuracy
FROM review_statistics rs
JOIN subjects s ON rs.subject_id = s.id
GROUP BY s.level
ORDER BY s.level;

-- Kanji vs Vocabulary accuracy comparison for same level
SELECT 
    s.level,
    ROUND(AVG(CASE WHEN s.object = 'kanji' THEN rs.percentage_correct END), 1) as kanji_acc,
    ROUND(AVG(CASE WHEN s.object = 'vocabulary' THEN rs.percentage_correct END), 1) as vocab_acc,
    COUNT(CASE WHEN s.object = 'kanji' THEN 1 END) as kanji_count,
    COUNT(CASE WHEN s.object = 'vocabulary' THEN 1 END) as vocab_count
FROM review_statistics rs
JOIN subjects s ON rs.subject_id = s.id
WHERE s.object IN ('kanji', 'vocabulary')
GROUP BY s.level
ORDER BY s.level;

-- ============================================
-- LEVEL PROGRESSION
-- ============================================

-- Time spent at each level
SELECT 
    level,
    unlocked_at,
    started_at,
    passed_at,
    CASE 
        WHEN started_at IS NULL THEN 'Not started'
        WHEN passed_at IS NULL THEN 'In progress'
        ELSE CAST(ROUND(julianday(passed_at) - julianday(started_at)) AS INTEGER) || ' days'
    END as time_to_pass,
    CASE 
        WHEN abandoned_at IS NOT NULL THEN '⚠️ RESET'
        WHEN completed_at IS NOT NULL THEN '✓ Complete'
        WHEN passed_at IS NOT NULL THEN '✓ Passed'
        WHEN started_at IS NOT NULL THEN '⋯ In Progress'
        ELSE '○ Unlocked'
    END as status
FROM level_progressions
ORDER BY level;

-- Average time to pass per level
SELECT 
    level,
    CAST(ROUND(julianday(passed_at) - julianday(started_at)) AS INTEGER) as days_to_pass
FROM level_progressions
WHERE started_at IS NOT NULL AND passed_at IS NOT NULL
ORDER BY days_to_pass DESC;

-- ============================================
-- SUBJECT RELATIONSHIPS
-- ============================================

-- What radicals compose a kanji?
-- (requires subjects.component_subject_ids JSON)
SELECT 
    s.characters as kanji,
    json_extract(s.meanings, '$[0]') as meaning,
    s.component_subject_ids as components
FROM subjects s
WHERE s.object = 'kanji' AND s.characters = '来';

-- What vocabulary uses a specific kanji?
-- (requires subjects.vocabulary_ids JSON)
SELECT 
    s.characters as kanji,
    json_extract(s.meanings, '$[0]') as kanji_meaning,
    s.vocabulary_ids
FROM subjects s
WHERE s.object = 'kanji' AND s.characters = '来';

-- Find all vocabulary for kanji in level 5
SELECT 
    s.characters as kanji,
    json_extract(s.meanings, '$[0]') as kanji_meaning,
    v.characters as vocab,
    json_extract(v.meanings, '$[0]') as vocab_meaning
FROM subjects s
JOIN subjects v ON json_extract(s.vocabulary_ids, '$') LIKE '%' || v.id || '%'
WHERE s.object = 'kanji' AND s.level = 5
  AND v.object = 'vocabulary'
LIMIT 10;

-- ============================================
-- REVIEW PATTERNS (if reviews table populated)
-- ============================================

-- Reviews per day (last 30 days) - requires reviews table
SELECT 
    DATE(created_at) as day,
    COUNT(*) as review_count,
    SUM(incorrect_meaning_answers + incorrect_reading_answers) as total_wrong,
    ROUND(100.0 * (1.0 - CAST(SUM(incorrect_meaning_answers + incorrect_reading_answers) AS FLOAT) / 
          (COUNT(*) * 2)), 1) as accuracy
FROM reviews
WHERE created_at > datetime('now', '-30 days')
GROUP BY DATE(created_at)
ORDER BY day DESC;

-- Most common mistake combinations
SELECT 
    incorrect_meaning_answers as meaning_wrong,
    incorrect_reading_answers as reading_wrong,
    COUNT(*) as frequency
FROM reviews
GROUP BY incorrect_meaning_answers, incorrect_reading_answers
ORDER BY frequency DESC
LIMIT 10;
```

### scripts/queries.py

```python
#!/usr/bin/env python3
"""
WaniKani Query Tool - Common reports and insights from synced data.
"""

import sqlite3
import json
import argparse
from pathlib import Path
from datetime import datetime

DB_FILENAME = "wanikani.db"


class WaniKaniQueries:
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

    def show_leeches(self, limit=15, min_fails=5):
        """Show kanji/vocab that keep falling back (reading/meaning streak <= 2)."""
        rows = self._query('''
            SELECT 
                s.characters,
                s.object as subject_type,
                s.level,
                json_extract(s.meanings, '$[0]') as meaning,
                json_extract(s.readings, '$[0]') as reading,
                a.srs_stage,
                rs.meaning_incorrect + rs.reading_incorrect as total_fails,
                rs.percentage_correct as accuracy,
                rs.meaning_current_streak,
                rs.reading_current_streak,
                rs.meaning_max_streak,
                rs.reading_max_streak
            FROM review_statistics rs
            JOIN assignments a ON rs.subject_id = a.subject_id
            JOIN subjects s ON rs.subject_id = s.id
            WHERE (rs.reading_current_streak <= 2 OR rs.meaning_current_streak <= 2)
              AND (rs.meaning_incorrect + rs.reading_incorrect) >= ?
            ORDER BY total_fails DESC, accuracy ASC
            LIMIT ?
        ''', (min_fails, limit))

        if not rows:
            print("No leeches found matching criteria.")
            return

        print(f"=== TOP {limit} LEACHES (weak streaks, {min_fails}+ fails) ===")
        print()

        srs_names = ['Locked', 'App I', 'App II', 'App III', 'App IV', 
                     'Guru I', 'Guru II', 'Master', 'Enlightened', 'Burned']

        for i, row in enumerate(rows, 1):
            r = dict(row)
            srs_name = srs_names[r['srs_stage']] if r['srs_stage'] is not None else '?'
            
            print(f"{i}. {r['characters']} ({r['meaning']})")
            print(f"   Type: {r['subject_type']} | Level: {r['level']} | SRS: {srs_name}")
            if r['reading']:
                print(f"   Reading: {r['reading']}")
            print(f"   Accuracy: {r['accuracy']:.0f}% | Fails: {r['total_fails']}")
            
            issues = []
            if r['reading_current_streak'] <= 2 and r['subject_type'] in ('kanji', 'vocabulary'):
                issues.append(f"reading streak {r['reading_current_streak']}")
            if r['meaning_current_streak'] <= 2:
                issues.append(f"meaning streak {r['meaning_current_streak']}")
            if issues:
                print(f"   🔴 Weak: {', '.join(issues)}")
            print()

    def show_srs_distribution(self):
        """Show items per SRS stage."""
        rows = self._query('''
            SELECT 
                a.srs_stage,
                COUNT(*) as count,
                s.object as subject_type
            FROM assignments a
            LEFT JOIN subjects s ON a.subject_id = s.id
            GROUP BY a.srs_stage, s.object
            ORDER BY a.srs_stage, s.object
        ''')

        print("=== SRS STAGE DISTRIBUTION ===")
        print()
        
        srs_names = ['Locked', 'App I', 'App II', 'App III', 'App IV', 
                     'Guru I', 'Guru II', 'Master', 'Enlightened', 'Burned']
        
        # Aggregate by stage
        stage_counts = {i: {'total': 0, 'kanji': 0, 'vocabulary': 0, 'radical': 0, 'kana_vocabulary': 0} 
                       for i in range(10)}
        
        for row in rows:
            stage = row['srs_stage'] if row['srs_stage'] is not None else 0
            obj = row['subject_type'] or 'unknown'
            count = row['count']
            stage_counts[stage]['total'] += count
            if obj in stage_counts[stage]:
                stage_counts[stage][obj] += count

        # Print table
        print(f"{'Stage':<12} {'Total':>6} {'Kanji':>6} {'Vocab':>6} {'Radical':>8}")
        print("-" * 44)
        for stage in range(10):
            data = stage_counts[stage]
            if data['total'] > 0:
                print(f"{srs_names[stage]:<12} {data['total']:>6} {data['kanji']:>6} "
                      f"{data['vocabulary']:>6} {data['radical']:>8}")
        
        # Summary
        total = sum(s['total'] for s in stage_counts.values())
        apprentice = sum(stage_counts[i]['total'] for i in range(1, 5))
        guru = sum(stage_counts[i]['total'] for i in range(5, 7))
        master = stage_counts[7]['total']
        enlightened = stage_counts[8]['total']
        burned = stage_counts[9]['total']
        locked = stage_counts[0]['total']
        
        print()
        print(f"Summary: {total} total items")
        print(f"  Apprentice (1-4): {apprentice} items in active review")
        print(f"  Guru (5-6): {guru} items (passed, unlocking new content)")
        print(f"  Master (7): {master} items")
        print(f"  Enlightened (8): {enlightened} items")
        print(f"  Burned (9): {burned} items (complete)")
        print(f"  Locked (0): {locked} items not yet available")
        print()

    def show_level_progress(self):
        """Show progress through each level."""
        rows = self._query('''
            SELECT 
                level,
                unlocked_at,
                started_at,
                passed_at,
                completed_at,
                abandoned_at,
                CASE 
                    WHEN abandoned_at IS NOT NULL THEN 'abandoned'
                    WHEN completed_at IS NOT NULL THEN 'completed'
                    WHEN passed_at IS NOT NULL THEN 'passed'
                    WHEN started_at IS NOT NULL THEN 'in_progress'
                    WHEN unlocked_at IS NOT NULL THEN 'unlocked'
                    ELSE 'locked'
                END as status
            FROM level_progressions
            ORDER BY level
        ''')

        if not rows:
            print("No level progression data found.")
            return

        print("=== LEVEL PROGRESSION ===")
        print()
        print(f"{'Lvl':>3} {'Status':<12} {'Unlocked':<12} {'Started':<12} {'Passed':<12} {'Days to Pass':>12}")
        print("-" * 70)

        for row in rows:
            r = dict(row)
            status = r['status']
            unlocked = r['unlocked_at'][:10] if r['unlocked_at'] else '-'
            started = r['started_at'][:10] if r['started_at'] else '-'
            passed = r['passed_at'][:10] if r['passed_at'] else '-'
            
            days = '-'
            if r['started_at'] and r['passed_at']:
                start = datetime.fromisoformat(r['started_at'].replace('Z', '+00:00'))
                end = datetime.fromisoformat(r['passed_at'].replace('Z', '+00:00'))
                days = str((end - start).days)
            elif r['abandoned_at']:
                days = 'abandoned'
            
            print(f"{r['level']:>3} {status:<12} {unlocked:<12} {started:<12} {passed:<12} {days:>12}")
        print()

    def show_critical_items(self, limit=10):
        """Show items close to dropping in SRS ( Guru with weak streaks)."""
        rows = self._query('''
            SELECT 
                s.characters,
                s.object as subject_type,
                s.level,
                json_extract(s.meanings, '$[0]') as meaning,
                json_extract(s.readings, '$[0]') as reading,
                a.srs_stage,
                a.available_at,
                rs.percentage_correct as accuracy,
                rs.reading_current_streak,
                rs.meaning_current_streak,
                rs.meaning_incorrect + rs.reading_incorrect as total_fails
            FROM assignments a
            JOIN subjects s ON a.subject_id = s.id
            JOIN review_statistics rs ON a.subject_id = rs.subject_id
            WHERE a.srs_stage IN (5, 6, 7, 8)  -- Guru, Master, Enlightened
              AND (rs.reading_current_streak <= 2 OR rs.meaning_current_streak <= 2)
            ORDER BY a.srs_stage DESC, rs.percentage_correct ASC
            LIMIT ?
        ''', (limit,))

        if not rows:
            print("No critical items found.")
            return

        print(f"=== CRITICAL ITEMS (High SRS + Weak Streak = Risk of Falling Back) ===")
        print()
        
        srs_names = ['Locked', 'App I', 'App II', 'App III', 'App IV', 
                     'Guru I', 'Guru II', 'Master', 'Enlightened', 'Burned']

        for i, row in enumerate(rows, 1):
            r = dict(row)
            srs_name = srs_names[r['srs_stage']] if r['srs_stage'] is not None else '?'
            next_review = r['available_at'][:10] if r['available_at'] else 'available'
            
            print(f"{i}. {r['characters']} ({r['meaning']}) - Level {r['level']}")
            print(f"   SRS: {srs_name} | Accuracy: {r['accuracy']:.0f}% | Fails: {r['total_fails']}")
            print(f"   Next review: {next_review}")
            
            warnings = []
            if r['reading_current_streak'] and r['reading_current_streak'] <= 1:
                warnings.append("⚠️ reading streak critical")
            if r['meaning_current_streak'] and r['meaning_current_streak'] <= 1:
                warnings.append("⚠️ meaning streak critical")
            if warnings:
                print(f"   {' | '.join(warnings)}")
            print()

    def show_accuracy_by_type(self):
        """Show accuracy statistics by subject type."""
        rows = self._query('''
            SELECT 
                subject_type,
                COUNT(*) as count,
                ROUND(AVG(percentage_correct), 1) as avg_accuracy,
                ROUND(MIN(percentage_correct), 1) as min_accuracy,
                ROUND(MAX(percentage_correct), 1) as max_accuracy
            FROM review_statistics
            GROUP BY subject_type
        ''')

        print("=== ACCURACY BY SUBJECT TYPE ===")
        print()
        print(f"{'Type':<15} {'Count':>6} {'Avg Acc':>10} {'Min':>8} {'Max':>8}")
        print("-" * 51)
        
        for row in rows:
            print(f"{row['subject_type']:<15} {row['count']:>6} {row['avg_accuracy']:>9}% "
                  f"{row['min_accuracy']:>7}% {row['max_accuracy']:>7}%")
        print()

    def show_recent_mistakes(self, days=7, limit=10):
        """Show items with recent incorrect answers (requires reviews table)."""
        # Check if reviews table has data
        count = self._query("SELECT COUNT(*) as c FROM reviews")[0]['c']
        if count == 0:
            print("No review history available. Reviews table is empty (may need pagination fix in sync).")
            print("Showing items with highest total incorrect answers instead:")
            print()
            
            rows = self._query('''
                SELECT 
                    s.characters,
                    s.object as subject_type,
                    s.level,
                    json_extract(s.meanings, '$[0]') as meaning,
                    rs.meaning_incorrect + rs.reading_incorrect as total_fails,
                    rs.percentage_correct as accuracy
                FROM review_statistics rs
                JOIN subjects s ON rs.subject_id = s.id
                ORDER BY total_fails DESC
                LIMIT ?
            ''', (limit,))
            
            for i, row in enumerate(rows, 1):
                print(f"{i}. {row['characters']} ({row['meaning']}) - {row['total_fails']} fails, {row['accuracy']:.0f}%")
            print()
            return

        rows = self._query('''
            SELECT 
                s.characters,
                s.object as subject_type,
                json_extract(s.meanings, '$[0]') as meaning,
                r.incorrect_meaning_answers + r.incorrect_reading_answers as wrong,
                r.created_at
            FROM reviews r
            JOIN subjects s ON r.subject_id = s.id
            WHERE r.created_at > datetime('now', '-{} days')
              AND (r.incorrect_meaning_answers > 0 OR r.incorrect_reading_answers > 0)
            ORDER BY wrong DESC, r.created_at DESC
            LIMIT ?
        '''.format(days), (limit,))

        if rows:
            print(f"=== RECENT MISTAKES (last {days} days) ===")
            for row in rows:
                print(f"  {row['characters']} ({row['meaning']}): {row['wrong']} wrong on {row['created_at'][:10]}")
        else:
            print(f"No mistakes found in last {days} days.")
        print()


def main():
    parser = argparse.ArgumentParser(description="Query WaniKani synced data")
    parser.add_argument("--data-dir", "-d", default=".", help="Directory with wanikani.db")
    
    subparsers = parser.add_subparsers(dest="command", help="Available queries")
    
    # leeches
    leeches_parser = subparsers.add_parser("leeches", help="Show items with weak streaks")
    leeches_parser.add_argument("--limit", "-n", type=int, default=15)
    leeches_parser.add_argument("--min-fails", type=int, default=5)
    
    # srs
    subparsers.add_parser("srs", help="Show SRS stage distribution")
    
    # levels
    subparsers.add_parser("levels", help="Show level progression")
    
    # critical
    critical_parser = subparsers.add_parser("critical", help="Show high-SRS items at risk")
    critical_parser.add_argument("--limit", "-n", type=int, default=10)
    
    # accuracy
    subparsers.add_parser("accuracy", help="Show accuracy by subject type")
    
    # recent
    recent_parser = subparsers.add_parser("recent", help="Show recent mistakes")
    recent_parser.add_argument("--days", type=int, default=7)
    recent_parser.add_argument("--limit", "-n", type=int, default=10)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    queries = WaniKaniQueries(Path(args.data_dir))
    
    if args.command == "leeches":
        queries.show_leeches(args.limit, args.min_fails)
    elif args.command == "srs":
        queries.show_srs_distribution()
    elif args.command == "levels":
        queries.show_level_progress()
    elif args.command == "critical":
        queries.show_critical_items(args.limit)
    elif args.command == "accuracy":
        queries.show_accuracy_by_type()
    elif args.command == "recent":
        queries.show_recent_mistakes(args.days, args.limit)


if __name__ == "__main__":
    main()
```

### scripts/sync.py

```python
#!/usr/bin/env python3
"""
WaniKani Progress Sync Tool
Fetches user progress data from WaniKani API and stores locally for analysis.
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

API_BASE = "https://api.wanikani.com/v2"
REVISION = "20170710"
DB_FILENAME = "wanikani.db"

class WaniKaniSync:
    def __init__(self, api_token: str, data_dir: Optional[Path] = None):
        self.api_token = api_token
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Wanikani-Revision": REVISION,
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

        # User info (id is UUID string)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user (
                id TEXT PRIMARY KEY,
                username TEXT,
                level INTEGER,
                max_level_granted INTEGER,
                started_at TEXT,
                subscribed INTEGER,
                subscription_type TEXT,
                period_ends_at TEXT,
                updated_at TEXT
            )
        """)

        # Assignments (user progress on subjects)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INTEGER PRIMARY KEY,
                subject_id INTEGER,
                subject_type TEXT,
                srs_stage INTEGER,
                level INTEGER,
                unlocked_at TEXT,
                started_at TEXT,
                passed_at TEXT,
                burned_at TEXT,
                available_at TEXT,
                resurrected_at TEXT,
                hidden INTEGER,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Level progressions
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS level_progressions (
                id INTEGER PRIMARY KEY,
                level INTEGER,
                unlocked_at TEXT,
                started_at TEXT,
                passed_at TEXT,
                completed_at TEXT,
                abandoned_at TEXT,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Reviews
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY,
                assignment_id INTEGER,
                subject_id INTEGER,
                spaced_repetition_system_id INTEGER,
                starting_srs_stage INTEGER,
                ending_srs_stage INTEGER,
                incorrect_meaning_answers INTEGER,
                incorrect_reading_answers INTEGER,
                created_at TEXT
            )
        """)

        # Review statistics
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS review_statistics (
                id INTEGER PRIMARY KEY,
                subject_id INTEGER,
                subject_type TEXT,
                meaning_correct INTEGER,
                meaning_current_streak INTEGER,
                meaning_incorrect INTEGER,
                meaning_max_streak INTEGER,
                reading_correct INTEGER,
                reading_current_streak INTEGER,
                reading_incorrect INTEGER,
                reading_max_streak INTEGER,
                percentage_correct REAL,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Resets
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS resets (
                id INTEGER PRIMARY KEY,
                original_level INTEGER,
                target_level INTEGER,
                confirmed_at TEXT,
                created_at TEXT,
                updated_at TEXT
            )
        """)

        # Subjects (kanji, vocabulary, radicals - the actual learning content)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY,
                object TEXT,
                characters TEXT,
                level INTEGER,
                document_url TEXT,
                meaning_mnemonic TEXT,
                reading_mnemonic TEXT,
                meanings TEXT,
                readings TEXT,
                component_subject_ids TEXT,
                amalgamation_subject_ids TEXT,
                vocabulary_ids TEXT,
                parts_of_speech TEXT,
                pronunciation_audios TEXT,
                created_at TEXT,
                updated_at TEXT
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
        """Make GET request to WaniKani API."""
        url = f"{API_BASE}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params or {})
        response.raise_for_status()
        return response.json()

    def _fetch_collection(self, endpoint: str, updated_after: Optional[str] = None, **filters) -> list:
        """Fetch all pages of a collection endpoint."""
        all_data = []
        params = dict(filters)
        if updated_after:
            params["updated_after"] = updated_after

        while True:
            response = self._get(endpoint, params)
            all_data.extend(response.get("data", []))

            next_url = response.get("pages", {}).get("next_url")
            if not next_url:
                break

            # Extract page_after_id from next_url
            import urllib.parse
            parsed = urllib.parse.urlparse(next_url)
            query = urllib.parse.parse_qs(parsed.query)
            if "page_after_id" in query:
                params["page_after_id"] = query["page_after_id"][0]
            else:
                break

        return all_data

    def sync_user(self) -> dict:
        """Sync user data."""
        data = self._get("user")
        user = data.get("data", {})

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM user")
        cursor.execute("""
            INSERT INTO user (id, username, level, max_level_granted, started_at,
                            subscribed, subscription_type, period_ends_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            user.get("id"),
            user.get("username"),
            user.get("level"),
            user.get("subscription", {}).get("max_level_granted"),
            user.get("started_at"),
            int(user.get("subscription", {}).get("active", False)),
            user.get("subscription", {}).get("type"),
            user.get("subscription", {}).get("period_ends_at"),
            data.get("data_updated_at")
        ))
        conn.commit()
        conn.close()

        return data

    def sync_assignments(self, full_sync: bool = False) -> int:
        """Sync assignments (user progress on subjects)."""
        updated_after = None if full_sync else self._get_last_sync("assignments")
        assignments = self._fetch_collection("assignments", updated_after=updated_after)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in assignments:
            data = item.get("data", {})
            cursor.execute("""
                INSERT OR REPLACE INTO assignments
                (id, subject_id, subject_type, srs_stage, level, unlocked_at, started_at,
                 passed_at, burned_at, available_at, resurrected_at, hidden, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                data.get("subject_id"),
                data.get("subject_type"),
                data.get("srs_stage"),
                data.get("level"),
                data.get("unlocked_at"),
                data.get("started_at"),
                data.get("passed_at"),
                data.get("burned_at"),
                data.get("available_at"),
                data.get("resurrected_at"),
                int(data.get("hidden", False)),
                data.get("created_at"),
                item.get("data_updated_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("assignments")
        return len(assignments)

    def sync_level_progressions(self, full_sync: bool = False) -> int:
        """Sync level progression data."""
        updated_after = None if full_sync else self._get_last_sync("level_progressions")
        progressions = self._fetch_collection("level_progressions", updated_after=updated_after)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in progressions:
            data = item.get("data", {})
            cursor.execute("""
                INSERT OR REPLACE INTO level_progressions
                (id, level, unlocked_at, started_at, passed_at, completed_at, abandoned_at,
                 created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                data.get("level"),
                data.get("unlocked_at"),
                data.get("started_at"),
                data.get("passed_at"),
                data.get("completed_at"),
                data.get("abandoned_at"),
                data.get("created_at"),
                item.get("data_updated_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("level_progressions")
        return len(progressions)

    def sync_reviews(self, full_sync: bool = False) -> int:
        """Sync review history."""
        updated_after = None if full_sync else self._get_last_sync("reviews")
        reviews = self._fetch_collection("reviews", updated_after=updated_after)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in reviews:
            data = item.get("data", {})
            cursor.execute("""
                INSERT OR REPLACE INTO reviews
                (id, assignment_id, subject_id, spaced_repetition_system_id,
                 starting_srs_stage, ending_srs_stage, incorrect_meaning_answers,
                 incorrect_reading_answers, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                data.get("assignment_id"),
                data.get("subject_id"),
                data.get("spaced_repetition_system_id"),
                data.get("starting_srs_stage"),
                data.get("ending_srs_stage"),
                data.get("incorrect_meaning_answers"),
                data.get("incorrect_reading_answers"),
                data.get("created_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("reviews")
        return len(reviews)

    def sync_review_statistics(self, full_sync: bool = False) -> int:
        """Sync review statistics."""
        updated_after = None if full_sync else self._get_last_sync("review_statistics")
        stats = self._fetch_collection("review_statistics", updated_after=updated_after)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in stats:
            data = item.get("data", {})
            cursor.execute("""
                INSERT OR REPLACE INTO review_statistics
                (id, subject_id, subject_type, meaning_correct, meaning_current_streak,
                 meaning_incorrect, meaning_max_streak, reading_correct, reading_current_streak,
                 reading_incorrect, reading_max_streak, percentage_correct, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                data.get("subject_id"),
                data.get("subject_type"),
                data.get("meaning_correct"),
                data.get("meaning_current_streak"),
                data.get("meaning_incorrect"),
                data.get("meaning_max_streak"),
                data.get("reading_correct"),
                data.get("reading_current_streak"),
                data.get("reading_incorrect"),
                data.get("reading_max_streak"),
                data.get("percentage_correct"),
                data.get("created_at"),
                item.get("data_updated_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("review_statistics")
        return len(stats)

    def sync_resets(self, full_sync: bool = False) -> int:
        """Sync reset history."""
        updated_after = None if full_sync else self._get_last_sync("resets")
        resets = self._fetch_collection("resets", updated_after=updated_after)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in resets:
            data = item.get("data", {})
            cursor.execute("""
                INSERT OR REPLACE INTO resets
                (id, original_level, target_level, confirmed_at, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                data.get("original_level"),
                data.get("target_level"),
                data.get("confirmed_at"),
                data.get("created_at"),
                item.get("data_updated_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("resets")
        return len(resets)

    def sync_subjects(self, full_sync: bool = False, levels: Optional[list] = None) -> int:
        """Sync subject data (kanji, vocabulary, radicals).
        
        Subjects contain the actual characters, meanings, readings, and mnemonics.
        Optionally filter by levels to reduce API calls.
        """
        params = {}
        if levels:
            params["levels"] = ",".join(str(l) for l in levels)
        
        updated_after = None if full_sync else self._get_last_sync("subjects")
        subjects = self._fetch_collection("subjects", updated_after=updated_after, **params)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for item in subjects:
            data = item.get("data", {})
            
            # Extract meanings as JSON
            meanings = [m.get("meaning") for m in data.get("meanings", [])]
            
            # Extract readings as JSON (for kanji/vocab)
            readings = []
            if "readings" in data:
                readings = [r.get("reading") for r in data.get("readings", [])]
            
            # Extract component/amalgamation IDs
            component_ids = data.get("component_subject_ids", [])
            amalgamation_ids = data.get("amalgamation_subject_ids", [])
            vocab_ids = data.get("vocabulary_ids", [])
            
            cursor.execute("""
                INSERT OR REPLACE INTO subjects
                (id, object, characters, level, document_url, meaning_mnemonic,
                 reading_mnemonic, meanings, readings, component_subject_ids,
                 amalgamation_subject_ids, vocabulary_ids, parts_of_speech,
                 pronunciation_audios, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                item.get("id"),
                item.get("object"),
                data.get("characters"),
                data.get("level"),
                data.get("document_url"),
                data.get("meaning_mnemonic"),
                data.get("reading_mnemonic"),
                json.dumps(meanings),
                json.dumps(readings),
                json.dumps(component_ids),
                json.dumps(amalgamation_ids),
                json.dumps(vocab_ids),
                json.dumps(data.get("parts_of_speech", [])),
                json.dumps(data.get("pronunciation_audios", [])),
                data.get("created_at"),
                item.get("data_updated_at")
            ))

        conn.commit()
        conn.close()

        self._set_last_sync("subjects")
        return len(subjects)

    def _get_last_sync(self, table: str) -> Optional[str]:
        """Get timestamp of last sync for a table."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM sync_meta WHERE key = ?", (f"last_sync_{table}",))
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def _set_last_sync(self, table: str):
        """Update timestamp of last sync for a table."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = datetime.now(timezone.utc).isoformat()
        cursor.execute("""
            INSERT OR REPLACE INTO sync_meta (key, value, updated_at)
            VALUES (?, ?, ?)
        """, (f"last_sync_{table}", now, now))
        conn.commit()
        conn.close()

    def sync_all(self, full_sync: bool = False, include_subjects: bool = False, subject_levels: Optional[list] = None) -> dict:
        """Sync all WaniKani data."""
        results = {}

        print("Syncing user data...")
        results["user"] = self.sync_user()

        print("Syncing assignments...")
        results["assignments"] = self.sync_assignments(full_sync)

        print("Syncing level progressions...")
        results["level_progressions"] = self.sync_level_progressions(full_sync)

        print("Syncing reviews...")
        results["reviews"] = self.sync_reviews(full_sync)

        print("Syncing review statistics...")
        results["review_statistics"] = self.sync_review_statistics(full_sync)

        print("Syncing resets...")
        results["resets"] = self.sync_resets(full_sync)

        if include_subjects:
            print("Syncing subjects...")
            results["subjects"] = self.sync_subjects(full_sync, subject_levels)

        return results


def main():
    parser = argparse.ArgumentParser(description="Sync WaniKani progress data")
    parser.add_argument("--token", "-t", help="WaniKani API token (or set WANIKANI_API_TOKEN env var)")
    parser.add_argument("--data-dir", "-d", help="Directory to store data (default: current directory)")
    parser.add_argument("--full", "-f", action="store_true", help="Force full sync (ignore last sync time)")
    parser.add_argument("--user-only", action="store_true", help="Sync only user data")
    parser.add_argument("--assignments-only", action="store_true", help="Sync only assignments")
    parser.add_argument("--reviews-only", action="store_true", help="Sync only reviews")
    parser.add_argument("--subjects-only", action="store_true", help="Sync only subjects")
    parser.add_argument("--with-subjects", action="store_true", help="Include subjects in full sync")
    parser.add_argument("--subject-levels", help="Comma-separated levels to sync subjects (e.g., 1,2,3)")
    parser.add_argument("--stats", "-s", action="store_true", help="Show stats after sync")

    args = parser.parse_args()

    token = args.token or os.environ.get("WANIKANI_API_TOKEN")
    if not token:
        print("Error: WaniKani API token required. Provide via --token or WANIKANI_API_TOKEN env var.")
        sys.exit(1)

    data_dir = Path(args.data_dir) if args.data_dir else None

    sync = WaniKaniSync(token, data_dir)
    
    # Parse subject levels if provided
    subject_levels = None
    if args.subject_levels:
        subject_levels = [int(l.strip()) for l in args.subject_levels.split(",")]

    if args.user_only:
        result = sync.sync_user()
        print(f"User synced: {result.get('data', {}).get('username', 'unknown')} (Level {result.get('data', {}).get('level', '?')})")
    elif args.assignments_only:
        count = sync.sync_assignments(args.full)
        print(f"Synced {count} assignments")
    elif args.reviews_only:
        count = sync.sync_reviews(args.full)
        print(f"Synced {count} reviews")
    elif args.subjects_only:
        count = sync.sync_subjects(args.full, subject_levels)
        print(f"Synced {count} subjects")
    else:
        results = sync.sync_all(args.full, include_subjects=args.with_subjects, subject_levels=subject_levels)
        print("\nSync complete:")
        user = results.get("user", {}).get("data", {})
        print(f"  User: {user.get('username', 'unknown')} (Level {user.get('level', '?')})")
        print(f"  Assignments: {results.get('assignments', 0)} records")
        print(f"  Level progressions: {results.get('level_progressions', 0)} records")
        print(f"  Reviews: {results.get('reviews', 0)} records")
        print(f"  Review statistics: {results.get('review_statistics', 0)} records")
        print(f"  Resets: {results.get('resets', 0)} records")
        if args.with_subjects:
            print(f"  Subjects: {results.get('subjects', 0)} records")

    if args.stats:
        print("\nDatabase stats:")
        conn = sqlite3.connect(sync.db_path)
        cursor = conn.cursor()
        tables = ["assignments", "level_progressions", "reviews", "review_statistics", "resets", "subjects"]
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

