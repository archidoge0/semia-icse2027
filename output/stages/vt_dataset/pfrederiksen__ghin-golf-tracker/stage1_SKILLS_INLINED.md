# GHIN Golf Tracker

OpenClaw skill for analyzing GHIN (Golf Handicap and Information Network) golf statistics and handicap tracking.

## Description

This skill provides comprehensive analysis of golf statistics from GHIN data including handicap trends, scoring patterns, course performance, and historical breakdowns. The skill reads pre-collected GHIN data from a JSON file and computes detailed statistics in both human-readable and machine-readable formats.

**Key Features:**
- Current handicap index with trend analysis (improving/declining/stable)
- Lifetime totals including round counts and scoring extremes
- Best 5 differentials with course and date information
- Most played courses with round counts and average scores
- Year-by-year performance breakdown
- Scoring averages by par (3/4/5) when available
- Performance statistics (GIR%, fairways%, putts) when available
- Handicap range analysis with dates

## System Access

**File System:**
- **READ**: Single GHIN data JSON file (path provided as command-line argument)

**Network Access:** None

**Subprocess/Shell:** None

## What It Does NOT Do

This skill is designed for **data analysis only** and explicitly does NOT:

- **No network access**: Does not connect to GHIN.com or any external services
- **No web scraping**: Does not perform browser automation or web requests
- **No subprocess execution**: Does not run external commands or shell scripts
- **No file writes**: Does not create, modify, or delete any files
- **No credential handling**: Does not store, read, or manage login credentials
- **No data collection**: Does not gather GHIN data from external sources

**Data Collection**: GHIN does not offer a public API for score history. Data collection requires separate browser automation tooling (not included in this skill). See the README for guidance on how to populate the data file.

## Resources

### Scripts

- `scripts/ghin_stats.py` - Main analysis script (Python 3.8+ required)

## Usage

### Basic Analysis

```bash
python3 scripts/ghin_stats.py /path/to/ghin-data.json
```

### JSON Output

```bash
python3 scripts/ghin_stats.py /path/to/ghin-data.json --format json
```

### Expected Data Format

The script expects a JSON file with the following structure:

```json
{
  "handicap_index": 18.0,
  "lifetime_rounds": 83,
  "handicap_history": [
    {"date": "2026-02-02", "index": 18.0},
    {"date": "2026-01-15", "index": 17.8}
  ],
  "stats": {
    "par3_avg": 4.06,
    "par4_avg": 4.94,
    "par5_avg": 5.73,
    "gir_pct": 50,
    "fairways_pct": 65,
    "putts_avg": 31.2
  },
  "scores": [
    {
      "date": "2026-02-01",
      "score": "82A",
      "course": "Las Vegas Golf Club",
      "cr_slope": "68.0/117",
      "differential": 13.5
    }
  ]
}
```

### Example Output (Text Format)

```
GHIN Golf Statistics Report
==============================

Current Handicap: 18.0
Trend (last 5): ↗️  Improving

LIFETIME TOTALS
---------------
Total Rounds: 83
Best Score: 72
Worst Score: 95

BEST DIFFERENTIALS
-----------------
1. 8.2 - Pebble Beach Golf Links (2025-08-15)
2. 9.1 - Augusta National Golf Club (2025-09-22)
3. 10.4 - St. Andrews Old Course (2025-07-10)

MOST PLAYED COURSES
-------------------
Las Vegas Golf Club: 12 rounds (avg 84.2)
Phoenix Country Club: 8 rounds (avg 86.1)
Scottsdale National: 6 rounds (avg 82.9)

YEARLY BREAKDOWN
----------------
2026: 8 rounds (avg 83.4)
2025: 42 rounds (avg 84.7)
2024: 33 rounds (avg 87.2)
```

## Dependencies

- Python 3.8+
- Standard library only (json, sys, argparse, statistics, datetime, pathlib, collections, re)

## Installation

This skill can be installed via ClawHub:

```bash
clawhub install ghin-golf-tracker
```

Or manually by cloning the repository and placing it in your OpenClaw skills directory.

## Error Handling

The script provides specific error handling for:
- `FileNotFoundError`: When the specified JSON file doesn't exist
- `json.JSONDecodeError`: When the JSON file is malformed
- Graceful handling of missing or malformed data fields

## Output Formats

- **Text (default)**: Human-readable formatted report
- **JSON**: Machine-readable structured data for further processing

## Privacy & Security

- All processing is done locally on the provided data file
- No external network connections are made
- No credentials or sensitive data are stored or transmitted
- Data is processed in memory only with no persistent storage

## [Additional Markdown]

### README.md

# GHIN Golf Tracker

[![ClawHub](https://img.shields.io/badge/ClawHub-ghin--golf--tracker-blue?style=flat&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggZD0iTTEyIDJMMTMuMDkgOC4yNkwyMCA5TDEzLjA5IDE1Ljc0TDEyIDIyTDEwLjkxIDE1Ljc0TDQgOUwxMC45MSA4LjI2TDEyIDJaIiBmaWxsPSJ3aGl0ZSIvPgo8L3N2Zz4K)](https://clawhub.com/skills/ghin-golf-tracker)

OpenClaw skill for analyzing GHIN (Golf Handicap and Information Network) golf statistics and handicap tracking. **Analysis only** - reads local JSON file, no network access or credential handling. Data collection requires separate browser automation (see privacy notes below).

## Features

🏌️ **Comprehensive Golf Analytics**
- Current handicap index with trend analysis (improving/declining/stable based on last 5 revisions)
- Lifetime totals including round counts, best/worst scores
- Best 5 differentials with course and date information
- Most played courses with performance statistics

📊 **Detailed Performance Metrics**
- Year-by-year breakdown of rounds and scoring averages
- Par-specific scoring averages (Par 3, 4, 5) when available
- Performance statistics (GIR%, fairways hit%, average putts)
- Handicap range analysis with historical highs and lows

📈 **Multiple Output Formats**
- Human-readable text reports for quick review
- JSON output for programmatic processing and integration
- Detailed course-by-course performance analysis

🔒 **Privacy-First Design**
- No network connections or external API calls
- No credential storage or authentication required
- Local file processing only
- No data writes or persistent storage

## Installation

### Via ClawHub (Recommended)

```bash
clawhub install ghin-golf-tracker
```

### Manual Installation

1. Clone this repository to your OpenClaw skills directory:
```bash
git clone https://github.com/pfrederiksen/ghin-golf-tracker.git
cd ghin-golf-tracker
```

2. The skill is ready to use - no additional dependencies required!

## Requirements

- Python 3.8+
- Standard library only (no external packages)
- GHIN data JSON file (collected separately by OpenClaw agent)

## Usage

### Basic Analysis

```bash
python3 scripts/ghin_stats.py /path/to/ghin-data.json
```

### JSON Output

```bash
python3 scripts/ghin_stats.py /path/to/ghin-data.json --format json
```

### Help

```bash
python3 scripts/ghin_stats.py --help
```

## Getting Your GHIN Data

**Data Collection Required:** GHIN does not offer a public API for score history. The data must be collected separately using browser automation or manual export before using this analysis skill.

**This skill does NOT perform data collection.** It only analyzes pre-existing JSON data files.

### Data Collection Options

1. **Manual Export** (Most Secure): Log into GHIN.com manually and export your data
2. **Browser Automation** (Privacy Risk): Use tools like browser-use, Selenium, or Playwright to scrape data
3. **OpenClaw Agent**: Let your OpenClaw agent handle the scraping using browser-use

⚠️ **Important:** Any automated data collection method will require transmitting your GHIN credentials to external services. This skill itself never handles credentials or performs network requests.

### Required Data Points

| Section | Data Needed |
|---------|-------------|
| Score History | Date, score + type, course, CR/slope, differential (per year) |
| Handicap Index | Current index, effective date |
| Revision History | Historical index values with revision dates |

**Note:** GHIN shows one year at a time — you'll need to cycle through each year filter to get complete lifetime data. Score types: `A` = adjusted, `C` = combined 9+9, `H` = home, `Ai` = imputed (exclude from stats).

## Expected Data Format

The script processes GHIN data in JSON format:

```json
{
  "handicap_index": 18.0,
  "lifetime_rounds": 83,
  "handicap_history": [
    {"date": "2026-02-02", "index": 18.0},
    {"date": "2026-01-15", "index": 17.8}
  ],
  "stats": {
    "par3_avg": 4.06,
    "par4_avg": 4.94,
    "par5_avg": 5.73,
    "gir_pct": 50,
    "fairways_pct": 65,
    "putts_avg": 31.2
  },
  "scores": [
    {
      "date": "2026-02-01",
      "score": "82A",
      "course": "Las Vegas Golf Club",
      "cr_slope": "68.0/117",
      "differential": 13.5
    }
  ]
}
```

## Sample Output

```
GHIN Golf Statistics Report
==============================

Current Handicap: 18.0
Trend (last 5): ↗️  Improving

LIFETIME TOTALS
---------------
Total Rounds: 83
Best Score: 72
Worst Score: 95

BEST DIFFERENTIALS
-----------------
1. 8.2 - Pebble Beach Golf Links (2025-08-15)
2. 9.1 - Augusta National Golf Club (2025-09-22)
3. 10.4 - St. Andrews Old Course (2025-07-10)

MOST PLAYED COURSES
-------------------
Las Vegas Golf Club: 12 rounds (avg 84.2)
Phoenix Country Club: 8 rounds (avg 86.1)
Scottsdale National: 6 rounds (avg 82.9)
```

## Data Collection

**Important Note**: This skill only processes already-collected GHIN data. It does NOT collect data from GHIN.com itself.

Data collection is handled separately by the OpenClaw agent using browser automation. This separation ensures:
- Better security (no credentials in this skill)
- Cleaner separation of concerns
- Offline analysis capabilities
- No rate limiting or blocking concerns

## What This Skill Does NOT Do

- ❌ No network access or web scraping
- ❌ No subprocess execution or shell commands  
- ❌ No file writes or data persistence
- ❌ No credential handling or authentication
- ❌ No external API calls or database connections

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Support

- 🐛 Bug reports: [GitHub Issues](https://github.com/pfrederiksen/ghin-golf-tracker/issues)
- 💬 Questions: [ClawHub Community](https://clawhub.com/community)
- 📧 Direct support: Open an issue on GitHub

---

Built with ❤️ for the OpenClaw community


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pfrederiksen",
  "slug": "ghin-golf-tracker",
  "displayName": "GHIN Golf Tracker",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771888014680,
    "commit": "https://github.com/openclaw/skills/commit/b43c0d64764998295021c54b2ede2a5fc1b9e467"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771739711347,
      "commit": "https://github.com/openclaw/skills/commit/5cd64e9581c2c50f0a3b94d3eae2bc54f75f19e7"
    }
  ]
}
```

### scripts/ghin_stats.py

```python
#!/usr/bin/env python3
"""
GHIN Golf Statistics Analyzer

This script reads a GHIN (Golf Handicap and Information Network) data JSON file 
and computes comprehensive golf statistics including handicap trends, scoring averages,
course performance, and historical breakdowns.

WHAT IT DOES:
- Reads a single JSON file containing GHIN data (path provided as CLI argument)
- Computes handicap trends, scoring statistics, and course performance metrics
- Outputs results in text or JSON format
- Analyzes historical data for trends and patterns

WHAT IT DOES NOT DO:
- No network calls or web scraping (GHIN data collection is handled separately by the agent)
- No subprocess execution or system commands
- No file writes or data persistence
- No credential handling or authentication
- No external API calls or database connections

The GHIN data collection itself is performed by the OpenClaw agent using browser automation.
This script only processes the already-collected data file.
"""

import json
import sys
import argparse
import statistics
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from collections import defaultdict, Counter


def parse_arguments() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Analyze GHIN golf statistics from JSON data file"
    )
    parser.add_argument(
        "json_file", 
        help="Path to GHIN data JSON file"
    )
    parser.add_argument(
        "--format", 
        choices=["text", "json"], 
        default="text",
        help="Output format (default: text)"
    )
    return parser.parse_args()


def load_ghin_data(file_path: str) -> Dict[str, Any]:
    """Load and parse GHIN data from JSON file.
    
    Args:
        file_path: Path to the JSON file containing GHIN data.
                   Must be a .json file containing expected GHIN keys.
        
    Returns:
        Dictionary containing parsed GHIN data
        
    Raises:
        FileNotFoundError: If the specified file doesn't exist
        ValueError: If the file is not a .json file or lacks GHIN data keys
    """
    resolved = Path(file_path).resolve()

    # Restrict to .json files only to prevent arbitrary file reads
    if resolved.suffix.lower() != ".json":
        raise ValueError("Input file must have a .json extension")

    if not resolved.is_file():
        raise FileNotFoundError(f"GHIN data file not found: {file_path}")

    try:
        with open(resolved, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        raise ValueError("File does not contain valid JSON")

    # Validate expected GHIN data structure (must have at least one key field)
    required_keys = {"scores", "handicap_index"}
    if not isinstance(data, dict) or not required_keys.intersection(data.keys()):
        raise ValueError("File does not appear to contain GHIN data (missing expected keys)")

    return data


def get_handicap_trend(handicap_history: List[Dict[str, Any]]) -> str:
    """Determine handicap trend based on recent history.
    
    Args:
        handicap_history: List of handicap history entries with date and index
        
    Returns:
        String indicating trend: "improving", "declining", "stable", or "insufficient_data"
    """
    if len(handicap_history) < 5:
        return "insufficient_data"
    
    # Sort by date and get last 5 entries
    sorted_history = sorted(handicap_history, key=lambda x: x["date"])
    recent_5 = sorted_history[-5:]
    
    indices = [entry["index"] for entry in recent_5]
    
    # Calculate trend using linear regression slope approximation
    n = len(indices)
    x_values = list(range(n))
    x_mean = statistics.mean(x_values)
    y_mean = statistics.mean(indices)
    
    numerator = sum((x_values[i] - x_mean) * (indices[i] - y_mean) for i in range(n))
    denominator = sum((x_values[i] - x_mean) ** 2 for i in range(n))
    
    if denominator == 0:
        return "stable"
    
    slope = numerator / denominator
    
    # Threshold for significant change (0.5 handicap points over 5 revisions)
    if slope > 0.1:
        return "declining"  # Handicap going up (getting worse)
    elif slope < -0.1:
        return "improving"  # Handicap going down (getting better)
    else:
        return "stable"


def extract_numeric_score(score_str: str) -> Optional[float]:
    """Extract numeric score from score string (e.g., '82A' -> 82).
    
    Args:
        score_str: Score string from GHIN data
        
    Returns:
        Numeric score value or None if cannot parse
    """
    if not score_str:
        return None
    
    # Remove non-numeric characters except decimal point
    import re
    numeric_part = re.match(r'(\d+(?:\.\d+)?)', str(score_str))
    if numeric_part:
        try:
            return float(numeric_part.group(1))
        except ValueError:
            return None
    return None


def get_best_differentials(scores: List[Dict[str, Any]], count: int = 5) -> List[Dict[str, Any]]:
    """Get the best (lowest) differentials with course and date info.
    
    Args:
        scores: List of score entries
        count: Number of best differentials to return
        
    Returns:
        List of best differential entries
    """
    valid_scores = [score for score in scores if score.get("differential") is not None]
    sorted_scores = sorted(valid_scores, key=lambda x: x["differential"])
    return sorted_scores[:count]


def analyze_courses(scores: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Analyze performance by course.
    
    Args:
        scores: List of score entries
        
    Returns:
        List of course statistics sorted by play frequency
    """
    course_stats = defaultdict(lambda: {"rounds": 0, "scores": []})
    
    for score_entry in scores:
        course = score_entry.get("course", "Unknown Course")
        numeric_score = extract_numeric_score(score_entry.get("score", ""))
        
        course_stats[course]["rounds"] += 1
        if numeric_score is not None:
            course_stats[course]["scores"].append(numeric_score)
    
    # Convert to list with averages
    result = []
    for course, stats in course_stats.items():
        avg_score = statistics.mean(stats["scores"]) if stats["scores"] else None
        result.append({
            "course": course,
            "rounds": stats["rounds"],
            "avg_score": round(avg_score, 1) if avg_score else None
        })
    
    return sorted(result, key=lambda x: x["rounds"], reverse=True)


def analyze_by_year(scores: List[Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """Analyze performance by year.
    
    Args:
        scores: List of score entries
        
    Returns:
        Dictionary with year as key and stats as values
    """
    yearly_stats = defaultdict(lambda: {"rounds": 0, "scores": []})
    
    for score_entry in scores:
        date_str = score_entry.get("date", "")
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")
            year = str(date_obj.year)
        except ValueError:
            continue
        
        numeric_score = extract_numeric_score(score_entry.get("score", ""))
        yearly_stats[year]["rounds"] += 1
        if numeric_score is not None:
            yearly_stats[year]["scores"].append(numeric_score)
    
    # Calculate averages
    result = {}
    for year, stats in yearly_stats.items():
        avg_score = statistics.mean(stats["scores"]) if stats["scores"] else None
        result[year] = {
            "rounds": stats["rounds"],
            "avg_score": round(avg_score, 1) if avg_score else None
        }
    
    return result


def get_handicap_extremes(handicap_history: List[Dict[str, Any]]) -> Tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
    """Get handicap high and low with dates.
    
    Args:
        handicap_history: List of handicap history entries
        
    Returns:
        Tuple of (lowest_handicap_entry, highest_handicap_entry)
    """
    if not handicap_history:
        return None, None
    
    sorted_by_index = sorted(handicap_history, key=lambda x: x["index"])
    lowest = sorted_by_index[0] if sorted_by_index else None
    highest = sorted_by_index[-1] if sorted_by_index else None
    
    return lowest, highest


def compute_statistics(data: Dict[str, Any]) -> Dict[str, Any]:
    """Compute all golf statistics from GHIN data.
    
    Args:
        data: Parsed GHIN data dictionary
        
    Returns:
        Dictionary containing computed statistics
    """
    stats = {}
    
    # Current handicap and trend
    stats["current_handicap"] = data.get("handicap_index")
    handicap_history = data.get("handicap_history", [])
    stats["handicap_trend"] = get_handicap_trend(handicap_history)
    
    # Lifetime totals
    stats["lifetime_rounds"] = data.get("lifetime_rounds", 0)
    
    scores = data.get("scores", [])
    numeric_scores = [extract_numeric_score(score.get("score", "")) for score in scores]
    valid_scores = [s for s in numeric_scores if s is not None]
    
    stats["low_score"] = min(valid_scores) if valid_scores else None
    stats["high_score"] = max(valid_scores) if valid_scores else None
    
    # Best differentials
    stats["best_differentials"] = get_best_differentials(scores)
    
    # Course analysis
    stats["courses"] = analyze_courses(scores)
    
    # Yearly breakdown
    stats["yearly_breakdown"] = analyze_by_year(scores)
    
    # Performance stats from data
    ghin_stats = data.get("stats", {})
    if ghin_stats:
        stats["performance"] = {
            "par3_avg": ghin_stats.get("par3_avg"),
            "par4_avg": ghin_stats.get("par4_avg"),
            "par5_avg": ghin_stats.get("par5_avg"),
            "gir_pct": ghin_stats.get("gir_pct"),
            "fairways_pct": ghin_stats.get("fairways_pct"),
            "putts_avg": ghin_stats.get("putts_avg")
        }
    
    # Handicap extremes
    lowest_hcp, highest_hcp = get_handicap_extremes(handicap_history)
    stats["handicap_low"] = lowest_hcp
    stats["handicap_high"] = highest_hcp
    
    return stats


def format_text_output(stats: Dict[str, Any]) -> str:
    """Format statistics as human-readable text.
    
    Args:
        stats: Computed statistics dictionary
        
    Returns:
        Formatted text string
    """
    lines = []
    lines.append("GHIN Golf Statistics Report")
    lines.append("=" * 30)
    lines.append("")
    
    # Current handicap and trend
    current_hcp = stats.get("current_handicap")
    if current_hcp is not None:
        trend = stats.get("handicap_trend", "unknown")
        trend_display = {
            "improving": "↗️  Improving",
            "declining": "↘️  Declining", 
            "stable": "→ Stable",
            "insufficient_data": "Insufficient data"
        }.get(trend, trend)
        
        lines.append(f"Current Handicap: {current_hcp}")
        lines.append(f"Trend (last 5): {trend_display}")
        lines.append("")
    
    # Lifetime totals
    lines.append("LIFETIME TOTALS")
    lines.append("-" * 15)
    lines.append(f"Total Rounds: {stats.get('lifetime_rounds', 0)}")
    if stats.get("low_score"):
        lines.append(f"Best Score: {stats['low_score']}")
    if stats.get("high_score"):
        lines.append(f"Worst Score: {stats['high_score']}")
    lines.append("")
    
    # Handicap extremes
    if stats.get("handicap_low") or stats.get("handicap_high"):
        lines.append("HANDICAP RANGE")
        lines.append("-" * 14)
        if stats.get("handicap_low"):
            hcp_low = stats["handicap_low"]
            lines.append(f"Lowest: {hcp_low['index']} ({hcp_low['date']})")
        if stats.get("handicap_high"):
            hcp_high = stats["handicap_high"]
            lines.append(f"Highest: {hcp_high['index']} ({hcp_high['date']})")
        lines.append("")
    
    # Best differentials
    best_diffs = stats.get("best_differentials", [])
    if best_diffs:
        lines.append("BEST DIFFERENTIALS")
        lines.append("-" * 17)
        for i, diff in enumerate(best_diffs, 1):
            course = diff.get("course", "Unknown")
            date = diff.get("date", "Unknown")
            differential = diff.get("differential", 0)
            lines.append(f"{i}. {differential:.1f} - {course} ({date})")
        lines.append("")
    
    # Course analysis
    courses = stats.get("courses", [])
    if courses:
        lines.append("MOST PLAYED COURSES")
        lines.append("-" * 19)
        for course in courses[:5]:  # Top 5
            name = course["course"]
            rounds = course["rounds"]
            avg = course["avg_score"]
            avg_str = f"avg {avg:.1f}" if avg else "no avg"
            lines.append(f"{name}: {rounds} rounds ({avg_str})")
        lines.append("")
    
    # Performance stats
    performance = stats.get("performance", {})
    if any(v is not None for v in performance.values()):
        lines.append("PERFORMANCE AVERAGES")
        lines.append("-" * 20)
        if performance.get("par3_avg"):
            lines.append(f"Par 3 Average: {performance['par3_avg']:.2f}")
        if performance.get("par4_avg"):
            lines.append(f"Par 4 Average: {performance['par4_avg']:.2f}")
        if performance.get("par5_avg"):
            lines.append(f"Par 5 Average: {performance['par5_avg']:.2f}")
        if performance.get("gir_pct"):
            lines.append(f"Greens in Regulation: {performance['gir_pct']:.1f}%")
        if performance.get("fairways_pct"):
            lines.append(f"Fairways Hit: {performance['fairways_pct']:.1f}%")
        if performance.get("putts_avg"):
            lines.append(f"Average Putts: {performance['putts_avg']:.1f}")
        lines.append("")
    
    # Yearly breakdown
    yearly = stats.get("yearly_breakdown", {})
    if yearly:
        lines.append("YEARLY BREAKDOWN")
        lines.append("-" * 16)
        for year in sorted(yearly.keys(), reverse=True):
            year_stats = yearly[year]
            rounds = year_stats["rounds"]
            avg = year_stats["avg_score"]
            avg_str = f"avg {avg:.1f}" if avg else "no avg"
            lines.append(f"{year}: {rounds} rounds ({avg_str})")
    
    return "\n".join(lines)


def format_json_output(stats: Dict[str, Any]) -> str:
    """Format statistics as JSON.
    
    Args:
        stats: Computed statistics dictionary
        
    Returns:
        JSON formatted string
    """
    return json.dumps(stats, indent=2, default=str)


def main() -> None:
    """Main function to run the GHIN statistics analyzer."""
    try:
        args = parse_arguments()
        
        # Load and parse data
        data = load_ghin_data(args.json_file)
        
        # Compute statistics
        stats = compute_statistics(data)
        
        # Output results
        if args.format == "json":
            print(format_json_output(stats))
        else:
            print(format_text_output(stats))
            
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in file", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

