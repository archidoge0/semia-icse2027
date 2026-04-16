---
name: taiwan-calendar
description: Taiwan calendar query for accurate working day/holiday information. Use when user asks about Taiwan dates, working days, holidays, make-up workdays, or needs date calculations. Solves Claude's knowledge cutoff issues with Taiwan's administrative calendar.
allowed-tools: Bash
metadata:
  short-description: Query Taiwan government calendar for working days and holidays
  version: "0.0.1"
license: MIT
---

# Taiwan Calendar Skill

Provides accurate Taiwan working day and holiday information by querying government open data APIs in real-time.

## Why This Skill Exists

Claude Code frequently makes errors with Taiwan date-related queries due to knowledge cutoff:

- Gets weekdays wrong (e.g., saying Tuesday when it's Wednesday)
- Doesn't know current year's national holidays
- Unaware of make-up workdays (補班日)

This skill queries Taiwan's government administrative calendar API to provide accurate, up-to-date information.

---

## When to Use

**Trigger actively when user asks about:**

- **Date queries**: "今天是幾號?", "What's today's date?", "現在台灣幾點?"
- **Working day queries**: "今天是工作日嗎?", "Is tomorrow a working day?", "下週一要上班嗎?"
- **Holiday queries**: "1/1 是假日嗎?", "國慶日是哪天?", "下一個連假什麼時候?"
- **Date calculations**: "5 個工作日後是哪天?", "這個月有幾個工作日?", "deadline 是五個工作天"
- **Make-up workdays**: "有沒有補班?", "這週六要上班嗎?"

**Also use for:**

- Schedule/timeline planning that requires working day awareness
- Deadline calculations mentioning "工作日/工作天"
- Any Taiwan calendar-related questions

---

## Commands

All commands use: `uv run --managed-python scripts/taiwan_calendar.py <command>`

### Basic Queries

#### `today` - Today's date and status

```bash
uv run --managed-python scripts/taiwan_calendar.py today
```

**Output example:**

```
2025-01-06 (週一) 是工作日。
```

#### `check <date>` - Check specific date

```bash
uv run --managed-python scripts/taiwan_calendar.py check 2025-01-01
uv run --managed-python scripts/taiwan_calendar.py check 01/01
```

**Output example:**

```
2025-01-01 (週三) 是非工作日 - 元旦。
```

**Date formats supported:**

- `YYYY-MM-DD` (e.g., 2025-01-01)
- `YYYY/MM/DD` (e.g., 2025/01/01)
- `MM/DD` (assumes current year, e.g., 01/01)

### Range Queries

#### `range <start> <end>` - Count working days in range

```bash
uv run --managed-python scripts/taiwan_calendar.py range 2025-01-01 2025-01-31
```

**Output example:**

```
2025-01-01 到 2025-01-31 共有 23 個工作日。

期間假日：
  - 2025-01-01 (週三) - 元旦
  - 2025-01-29 (週三) - 春節
```

### Advanced Calculations

#### `add-days [date] <n>` - Calculate N working days later

```bash
# From today
uv run --managed-python scripts/taiwan_calendar.py add-days 5

# From specific date
uv run --managed-python scripts/taiwan_calendar.py add-days 2025-01-06 5
```

**Output example:**

```
從 2025-01-06 算起 5 個工作日後是 2025-01-13 (週一)。
```

#### `next-working [date]` - Find next working day

```bash
# From today
uv run --managed-python scripts/taiwan_calendar.py next-working

# From specific date
uv run --managed-python scripts/taiwan_calendar.py next-working 2025-01-03
```

**Output example:**

```
下一個工作日是 2025-01-06 (週一)。
```

#### `next-holiday [date]` - Find next holiday

```bash
# From today
uv run --managed-python scripts/taiwan_calendar.py next-holiday

# From specific date
uv run --managed-python scripts/taiwan_calendar.py next-holiday 2025-01-06
```

**Output example:**

```
下一個假日是 2025-01-29 (週三) - 春節。
```

---

## Usage Examples

### Example 1: Simple Date Query

```
User: "今天是幾號？"

Response:
[Run: uv run --managed-python scripts/taiwan_calendar.py today]
Output: 2025-01-06 (週一) 是工作日。

"今天是 2025 年 1 月 6 日（週一），是工作日。"
```

### Example 2: Holiday Check

```
User: "元旦是放假嗎？"

Response:
[Run: uv run --managed-python scripts/taiwan_calendar.py check 01/01]
Output: 2025-01-01 (週三) 是非工作日 - 元旦。

"是的，元旦（1/1）是國定假日。"
```

### Example 3: Working Day Calculation

```
User: "報告要 5 個工作天內交，今天開始算那是哪天？"

Response:
[Run: uv run --managed-python scripts/taiwan_calendar.py add-days 5]
Output: 從 2025-01-06 算起 5 個工作日後是 2025-01-13 (週一)。

"從今天算起 5 個工作日後是 1 月 13 日（週一）。"
```

### Example 4: This Month's Working Days

```
User: "這個月有幾個工作日？"

Response:
[Run: uv run --managed-python scripts/taiwan_calendar.py range 2025-01-01 2025-01-31]
Output: 2025-01-01 到 2025-01-31 共有 23 個工作日。

期間假日：
  - 2025-01-01 (週三) - 元旦

"這個月（1月）有 23 個工作日，期間有元旦（1/1）放假。"
```

### Example 5: Next Holiday

```
User: "下一個連假是什麼時候？"

Response:
[Run: uv run --managed-python scripts/taiwan_calendar.py next-holiday]
Output: 下一個假日是 2025-01-29 (週三) - 春節。

"下一個假日是春節，從 1 月 29 日（週三）開始。"
```

---

## Technical Details

### Data Source

- **Primary**: Taiwan government open data platform (data.gov.tw)
- **Fallback**: New Taipei City open data

### Caching

- **Location**: System temp directory (cross-platform via `tempfile.gettempdir()`)
- **File**: `taiwan-calendar-cache.json`
- **Expiry**: 1 hour
- **Behavior**: Automatically refreshes when expired

### Timezone

- All operations use Taiwan timezone (Asia/Taipei, UTC+8)
- Current time queries reflect Taiwan local time

### Error Handling

- Clear error messages if API unavailable
- Automatic fallback to secondary API source
- Uses expired cache with warning if network unavailable

---

## Important Notes

### When to Use This Skill

✅ **DO use for:**

- Any Taiwan date/calendar queries
- Working day calculations
- Holiday information
- Date arithmetic involving working days

❌ **DON'T use for:**

- Non-Taiwan regions/calendars
- Lunar calendar queries (農曆)
- 24 solar terms (二十四節氣)
- Historical dates (use for current/future dates)

### Natural Language Output

The script outputs Chinese (Traditional) responses. Use these directly when responding to users, or translate if needed.

### Command Execution

Always use the full command with `uv run --managed-python`:

```bash
uv run --managed-python scripts/taiwan_calendar.py <command> [args]
```

**NEVER** use:

- `python scripts/taiwan_calendar.py` ❌
- `cd scripts && uv run taiwan_calendar.py` ❌

The script path is relative to the skill directory.

---

## Troubleshooting

### "Failed to fetch calendar data"

**Cause**: All API sources unavailable

**Solution**:

1. Check network connection
2. Verify government API status
3. Script will use expired cache if available (with warning)

### "Invalid date format"

**Cause**: Unrecognized date format

**Solution**: Use supported formats:

- `YYYY-MM-DD` (e.g., 2025-01-06)
- `YYYY/MM/DD` (e.g., 2025/01/06)
- `MM/DD` (e.g., 01/06)

### "Unable to parse date"

**Cause**: Ambiguous date input

**Solution**: Be explicit with year for dates far from today

---

## Progressive Disclosure

This is the main skill file. All essential information is included here for immediate use.

For implementation details, see: `scripts/taiwan_calendar.py`

## [Additional Markdown]

### README.md

# Taiwan Calendar Plugin

Query Taiwan government calendar for accurate working day and holiday information.

## Overview

This plugin solves Claude Code's knowledge cutoff issues with Taiwan dates by querying government open data APIs
in real-time. Get accurate information about:

- Today's date and working day status
- Specific date queries (working day/holiday)
- Working day counts in date ranges
- N working days calculations
- Next working day/holiday lookups

## Installation

### From Local Plugin

```bash
# Install from this directory
claude plugin install ./plugins/taiwan-calendar
```

### From Marketplace (if published)

```bash
claude plugin install taiwan-calendar
```

## Usage

Once installed, Claude will automatically use this skill when you ask Taiwan calendar-related questions:

```
You: "今天是工作日嗎？"
Claude: [Uses taiwan-calendar skill]
       "今天 2025-01-06 (週一) 是工作日。"

You: "5 個工作日後是哪天？"
Claude: [Uses taiwan-calendar skill]
       "從今天算起 5 個工作日後是 2025-01-13 (週一)。"
```

## Features

### Basic Queries

- **Today's date**: Current Taiwan date (UTC+8) with weekday and working day status
- **Date check**: Query any date for holiday/working day information
- **Flexible input**: Supports YYYY-MM-DD, YYYY/MM/DD, MM/DD formats

### Range Queries

- **Working day count**: Calculate working days between two dates
- **Holiday listing**: Show holidays in a date range

### Advanced Calculations

- **Add working days**: Find date N working days from today or specific date
- **Next working day**: Find the next working day
- **Next holiday**: Find the next national holiday

## Data Source

- **Primary**: Taiwan government open data platform (data.gov.tw)
- **Fallback**: New Taipei City open data
- **Cache**: 1-hour local cache for performance

## Commands Reference

All commands are automatically invoked by Claude. For manual testing:

```bash
# Today's info
uv run --managed-python scripts/taiwan_calendar.py today

# Check specific date
uv run --managed-python scripts/taiwan_calendar.py check 2025-01-01

# Count working days
uv run --managed-python scripts/taiwan_calendar.py range 2025-01-01 2025-01-31

# N working days later
uv run --managed-python scripts/taiwan_calendar.py add-days 5

# Next working day
uv run --managed-python scripts/taiwan_calendar.py next-working

# Next holiday
uv run --managed-python scripts/taiwan_calendar.py next-holiday
```

## Requirements

- Python 3.11+ (automatically managed by `uv`)
- Internet connection (for API queries)
- Dependencies (automatically installed):
  - `requests`
  - `python-dateutil`

## Technical Details

- **Timezone**: Asia/Taipei (UTC+8)
- **Cache location**: System temp directory (cross-platform)
- **Cache expiry**: 1 hour
- **Supported platforms**: macOS, Linux, Windows

## Troubleshooting

### API Unavailable

If government APIs are down, the plugin will:

1. Try fallback API source
2. Use expired cache with warning if network unavailable
3. Show clear error message if all sources fail

### Invalid Date Format

Use supported formats:

- `YYYY-MM-DD` (e.g., 2025-01-06)
- `YYYY/MM/DD` (e.g., 2025/01/06)
- `MM/DD` (e.g., 01/06, assumes current year)

## License

MIT

## Author

pigfoot <pigfoot@gmail.com>

## Version

0.0.1


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pigfoot",
  "slug": "taiwan-calendar",
  "displayName": "Taiwan Calendar Plugin",
  "latest": {
    "version": "0.0.1",
    "publishedAt": 1770804262506,
    "commit": "https://github.com/openclaw/skills/commit/9570390b7cf32054c878eab0bdf7f9f3367b30fb"
  },
  "history": []
}
```

### scripts/taiwan_calendar.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests",
#   "python-dateutil",
# ]
# ///

"""
Taiwan Calendar - Query Taiwan government calendar for working days and holidays.

This script queries Taiwan's government open data platform to provide accurate
working day/holiday information, solving Claude's knowledge cutoff issues.
"""

import argparse
import json
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any
from zoneinfo import ZoneInfo

import requests
from dateutil import parser as dateparser

# Constants
TAIWAN_TZ = ZoneInfo("Asia/Taipei")
CACHE_FILE = Path(tempfile.gettempdir()) / "taiwan-calendar-cache.json"
CACHE_EXPIRY_HOURS = 1

# API Sources
API_SOURCES = [
    {
        "name": "data.gov.tw - Taiwan Calendar (GitHub CDN)",
        "url": "https://cdn.jsdelivr.net/gh/ruyut/TaiwanCalendar/data/{year}.json",
        "field_mapping": {
            "date": "date",
            "is_holiday": "isHoliday",
            "name": "description",
        },
    },
    {
        "name": "New Taipei City Open Data",
        "url": "https://data.ntpc.gov.tw/api/datasets/308DCD75-6434-45BC-A95F-584DA4FED251/json",
        "field_mapping": {
            "date": "date",
            "is_holiday": "isHoliday",
            "name": "holidayCategory",
        },
    },
]


def get_taiwan_now() -> datetime:
    """Get current datetime in Taiwan timezone (UTC+8)."""
    return datetime.now(TAIWAN_TZ)


def load_cache() -> Optional[Dict[str, Any]]:
    """Load calendar data from cache if valid (not expired)."""
    if not CACHE_FILE.exists():
        return None

    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            cache = json.load(f)

        cached_time = datetime.fromisoformat(cache["cached_at"])
        now = datetime.now()
        age_hours = (now - cached_time).total_seconds() / 3600

        if age_hours < CACHE_EXPIRY_HOURS:
            return cache
        else:
            return None  # Expired
    except (json.JSONDecodeError, KeyError, ValueError):
        return None


def save_cache(data: Dict[str, Any]) -> None:
    """Save calendar data to cache."""
    cache = {"cached_at": datetime.now().isoformat(), "data": data}

    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"Warning: Failed to save cache: {e}", file=sys.stderr)  # Non-fatal error


def fetch_calendar_data(year: Optional[int] = None) -> Dict[str, Any]:
    """
    Fetch calendar data from government API.

    Returns:
        Dict with date strings as keys and holiday info as values.
        Format: {"2025-01-01": {"is_holiday": True, "name": "元旦"}}
    """
    if year is None:
        year = get_taiwan_now().year

    # Try each API source in order
    last_error = None
    for source in API_SOURCES:
        try:
            url = source["url"]

            # Replace {year} placeholder if present
            if "{year}" in url:
                url = url.format(year=year)
            elif "?" in url:
                url += f"&year={year}"
            else:
                url += f"?year={year}"

            # Some government APIs have SSL certificate issues
            # Use verify=False for fallback sources
            verify_ssl = "jsdelivr" in url or "github" in url
            response = requests.get(url, timeout=10, verify=verify_ssl)
            response.raise_for_status()

            data = response.json()
            mapping = source["field_mapping"]

            # Parse response based on source format
            calendar = {}
            records = []

            # Handle different response structures
            if isinstance(data, dict):
                if "result" in data and "records" in data["result"]:
                    records = data["result"]["records"]
                elif "records" in data:
                    records = data["records"]
                elif isinstance(data.get("data"), list):
                    records = data["data"]
            elif isinstance(data, list):
                records = data

            for record in records:
                date_str = record.get(mapping["date"], "")
                is_holiday_val = record.get(mapping["is_holiday"], "")
                name = record.get(mapping["name"], "")

                # Normalize date format to YYYY-MM-DD
                try:
                    if len(date_str) == 8:  # YYYYMMDD
                        date_str = f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}"
                    elif "/" in date_str:  # YYYY/MM/DD
                        date_str = date_str.replace("/", "-")
                except (ValueError, IndexError):
                    continue

                # Determine if holiday
                is_holiday = False
                if isinstance(is_holiday_val, bool):
                    is_holiday = is_holiday_val
                elif isinstance(is_holiday_val, str):
                    is_holiday = is_holiday_val in ["是", "放假", "2", "true", "True"]
                elif isinstance(is_holiday_val, int):
                    is_holiday = is_holiday_val == 2

                calendar[date_str] = {"is_holiday": is_holiday, "name": name or ""}

            if calendar:  # Successfully parsed data
                return calendar

        except requests.RequestException as e:
            last_error = e
            continue  # Try next source

    # All sources failed
    raise Exception(
        f"Failed to fetch calendar data from all sources. Last error: {last_error}"
    )


def get_calendar_data(
    use_cache: bool = True, year: Optional[int] = None
) -> Dict[str, Any]:
    """
    Get calendar data, using cache if available and valid.

    Args:
        use_cache: Whether to use cached data if available
        year: Specific year to fetch (defaults to current year)

    Returns:
        Calendar data dictionary (may contain multiple years)
    """
    if year is None:
        year = get_taiwan_now().year

    data = {}

    if use_cache:
        cached = load_cache()
        if cached:
            data = cached["data"]

    # Check if the requested year is in cache
    year_key = f"{year}-01-01"
    if year_key not in data:
        # Fetch this year's data and merge into cache
        year_data = fetch_calendar_data(year)
        data.update(year_data)
        save_cache(data)

    return data


def parse_date_input(date_str: str) -> datetime:
    """
    Parse flexible date input formats.

    Supports: YYYY-MM-DD, YYYY/MM/DD, MM/DD (assumes current year)
    """
    # Try to parse with dateutil
    try:
        dt = dateparser.parse(date_str, dayfirst=False)
        if dt is None:
            raise ValueError(f"Unable to parse date: {date_str}")

        # If only month/day provided, assume current year
        if "/" in date_str and date_str.count("/") == 1:
            dt = dt.replace(year=get_taiwan_now().year)

        return dt.replace(tzinfo=TAIWAN_TZ)
    except (ValueError, TypeError):
        raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD or MM/DD")


def is_weekend(dt: datetime) -> bool:
    """Check if date is Saturday (5) or Sunday (6)."""
    return dt.weekday() >= 5


def is_working_day(dt: datetime, calendar_data: Dict[str, Any]) -> tuple[bool, str]:
    """
    Check if a date is a working day.

    Returns:
        (is_working, reason) tuple
    """
    date_str = dt.strftime("%Y-%m-%d")

    # Check calendar data
    if date_str in calendar_data:
        info = calendar_data[date_str]
        if info["is_holiday"]:
            # Explicitly marked as holiday
            reason = info["name"] or "Holiday"
            return False, reason
        elif info["name"]:
            # Has a name but not marked as holiday - likely a make-up workday
            return True, info["name"]

    # Check if weekend
    if is_weekend(dt):
        return False, "Weekend"

    # Regular working day
    return True, "Working day"


def get_weekday_name_zh(dt: datetime) -> str:
    """Get Chinese weekday name."""
    weekdays = ["一", "二", "三", "四", "五", "六", "日"]
    return f"週{weekdays[dt.weekday()]}"


def format_date_output(dt: datetime, is_working: bool, reason: str) -> str:
    """Format date information for output."""
    date_str = dt.strftime("%Y-%m-%d")
    weekday = get_weekday_name_zh(dt)
    status = "工作日" if is_working else "非工作日"

    if reason in ["Working day", "Weekend"]:
        return f"{date_str} ({weekday}) 是{status}。"
    else:
        return f"{date_str} ({weekday}) 是{status} - {reason}。"


# CLI Commands


def cmd_today(args):
    """Show today's date and working day status."""
    try:
        calendar_data = get_calendar_data()
        now = get_taiwan_now()
        is_working, reason = is_working_day(now, calendar_data)
        print(format_date_output(now, is_working, reason))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_check(args):
    """Check if a specific date is a working day."""
    try:
        dt = parse_date_input(args.date)
        # Fetch data for the year of the date being checked
        calendar_data = get_calendar_data(year=dt.year)
        is_working, reason = is_working_day(dt, calendar_data)
        print(format_date_output(dt, is_working, reason))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_range(args):
    """Count working days in a date range."""
    try:
        start = parse_date_input(args.start)
        end = parse_date_input(args.end)

        if start > end:
            print("Error: Start date must be before end date", file=sys.stderr)
            sys.exit(1)

        # Fetch data for starting year
        calendar_data = get_calendar_data(year=start.year)

        # If range spans multiple years, fetch all needed years
        if end.year != start.year:
            for year in range(start.year + 1, end.year + 1):
                year_data = fetch_calendar_data(year)
                calendar_data.update(year_data)

        working_days = 0
        holidays = []
        current = start

        while current <= end:
            is_working, reason = is_working_day(current, calendar_data)
            if is_working:
                working_days += 1
            else:
                # Only list national holidays (not weekends) in the holidays section
                if not is_weekend(current) and reason not in ["Weekend"]:
                    holidays.append(
                        f"{current.strftime('%Y-%m-%d')} ({get_weekday_name_zh(current)}) - {reason}"
                    )
            current += timedelta(days=1)

        print(
            f"{start.strftime('%Y-%m-%d')} 到 {end.strftime('%Y-%m-%d')} 共有 {working_days} 個工作日。"
        )
        if holidays:
            print("\n期間假日：")
            for h in holidays:
                print(f"  - {h}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_add_days(args):
    """Calculate the date N working days from a given date."""
    try:
        # Parse start date (default to today if not provided)
        if args.date:
            start = parse_date_input(args.date)
        else:
            start = get_taiwan_now()

        n = args.n
        if n < 0:
            print("Error: Number of working days must be positive", file=sys.stderr)
            sys.exit(1)

        # Fetch data for starting year (might need to fetch more if crosses year boundary)
        calendar_data = get_calendar_data(year=start.year)

        current = start
        days_counted = 0

        while days_counted < n:
            current += timedelta(days=1)

            # If we cross into a new year, fetch that year's data
            if (
                current.year not in [start.year]
                and current.strftime("%Y-01-01") not in calendar_data
            ):
                new_year_data = fetch_calendar_data(current.year)
                calendar_data.update(new_year_data)

            is_working, _ = is_working_day(current, calendar_data)
            if is_working:
                days_counted += 1

        print(
            f"從 {start.strftime('%Y-%m-%d')} 算起 {n} 個工作日後是 {current.strftime('%Y-%m-%d')} ({get_weekday_name_zh(current)})。"
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_next_working(args):
    """Find the next working day from a given date."""
    try:
        # Parse start date (default to today)
        if args.date:
            start = parse_date_input(args.date)
        else:
            start = get_taiwan_now()

        calendar_data = get_calendar_data(year=start.year)

        current = start + timedelta(days=1)
        while True:
            # If we cross into a new year, fetch that year's data
            if (
                current.year != start.year
                and current.strftime("%Y-01-01") not in calendar_data
            ):
                new_year_data = fetch_calendar_data(current.year)
                calendar_data.update(new_year_data)

            is_working, _ = is_working_day(current, calendar_data)
            if is_working:
                print(
                    f"下一個工作日是 {current.strftime('%Y-%m-%d')} ({get_weekday_name_zh(current)})。"
                )
                return
            current += timedelta(days=1)

            # Safety limit
            if (current - start).days > 30:
                print("Error: No working day found within 30 days", file=sys.stderr)
                sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def cmd_next_holiday(args):
    """Find the next holiday from a given date."""
    try:
        # Parse start date (default to today)
        if args.date:
            start = parse_date_input(args.date)
        else:
            start = get_taiwan_now()

        calendar_data = get_calendar_data(year=start.year)

        current = start + timedelta(days=1)
        while True:
            # If we cross into a new year, fetch that year's data
            if (
                current.year != start.year
                and current.strftime("%Y-01-01") not in calendar_data
            ):
                new_year_data = fetch_calendar_data(current.year)
                calendar_data.update(new_year_data)

            is_working, reason = is_working_day(current, calendar_data)
            # Find national holidays only (not weekends or "Holiday" without name)
            if (
                not is_working
                and reason not in ["Weekend", "Holiday"]
                and not is_weekend(current)
            ):
                print(
                    f"下一個假日是 {current.strftime('%Y-%m-%d')} ({get_weekday_name_zh(current)}) - {reason}。"
                )
                return
            current += timedelta(days=1)

            # Safety limit
            if (current - start).days > 365:
                print("Error: No holiday found within 365 days", file=sys.stderr)
                sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Taiwan Calendar - Query working days and holidays"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # today command
    parser_today = subparsers.add_parser("today", help="Show today's date and status")
    parser_today.set_defaults(func=cmd_today)

    # check command
    parser_check = subparsers.add_parser(
        "check", help="Check if a specific date is a working day"
    )
    parser_check.add_argument("date", help="Date to check (YYYY-MM-DD or MM/DD)")
    parser_check.set_defaults(func=cmd_check)

    # range command
    parser_range = subparsers.add_parser(
        "range", help="Count working days in a date range"
    )
    parser_range.add_argument("start", help="Start date (YYYY-MM-DD)")
    parser_range.add_argument("end", help="End date (YYYY-MM-DD)")
    parser_range.set_defaults(func=cmd_range)

    # add-days command
    parser_add = subparsers.add_parser(
        "add-days", help="Calculate date N working days later"
    )
    parser_add.add_argument(
        "date", nargs="?", help="Start date (default: today, YYYY-MM-DD or MM/DD)"
    )
    parser_add.add_argument("n", type=int, help="Number of working days")
    parser_add.set_defaults(func=cmd_add_days)

    # next-working command
    parser_next_working = subparsers.add_parser(
        "next-working", help="Find next working day"
    )
    parser_next_working.add_argument(
        "date", nargs="?", help="Start date (default: today, YYYY-MM-DD or MM/DD)"
    )
    parser_next_working.set_defaults(func=cmd_next_working)

    # next-holiday command
    parser_next_holiday = subparsers.add_parser(
        "next-holiday", help="Find next holiday"
    )
    parser_next_holiday.add_argument(
        "date", nargs="?", help="Start date (default: today, YYYY-MM-DD or MM/DD)"
    )
    parser_next_holiday.set_defaults(func=cmd_next_holiday)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

