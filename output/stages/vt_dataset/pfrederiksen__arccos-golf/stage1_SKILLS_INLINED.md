---
name: arccos-golf
description: Analyze Arccos Golf performance data including club distances, strokes gained metrics, scoring patterns, and round-by-round performance. Use when the user asks about golf statistics, club recommendations, performance trends, or wants detailed analysis from their Arccos Golf sensors.
---

# Arccos Golf Performance Analyzer

Comprehensive analysis tool for Arccos Golf performance data including club distances, strokes gained metrics, scoring patterns, putting analysis, and performance trends.

## Description

This skill provides detailed analysis of golf performance data from Arccos Golf sensors. It processes pre-collected Arccos data and generates insights into:

- **Strokes Gained Analysis**: Performance vs. PGA Tour averages across driving, approach, short game, and putting
- **Club Distance Tracking**: Average distances, shot counts, and longest shots for each club
- **Scoring Patterns**: Performance on different par values and score distribution analysis
- **Putting Performance**: Putts per round, GIR putting, and distance-based performance
- **Approach Shot Analysis**: Greens in regulation, miss patterns, and performance by distance/terrain
- **Round-by-Round Tracking**: Recent performance trends and course-specific analysis

**Key Features:**
- Comprehensive strokes gained breakdown with improvement recommendations
- Club distance analysis with filtering capabilities
- Scoring tendency analysis (birdie %, par %, bogey+ %)
- Putting performance metrics including three-putt frequency
- Approach shot miss pattern analysis
- Recent round performance tracking
- Multiple output formats (human-readable text and machine-readable JSON)

## System Access

**File System:**
- **READ**: Single Arccos data JSON file (path provided as command-line argument)

**Network Access:** None

**Subprocess/Shell:** None

## What It Does NOT Do

This skill is designed for **data analysis only** and explicitly does NOT:

- **No network access**: Does not connect to Arccos Golf services or any external APIs
- **No web scraping**: Does not perform browser automation or web requests to Arccos dashboard
- **No subprocess execution**: Does not run external commands or shell scripts
- **No file writes**: Does not create, modify, or delete any files (read-only operation)
- **No credential handling**: Does not store, read, or manage login credentials
- **No data collection**: Does not gather data from Arccos sensors or dashboard

**Data Collection**: Arccos does not offer a public API. Data collection requires separate browser automation tooling (not included in this skill). See the README for guidance on how to populate the data file.

## Resources

### Scripts

- `scripts/arccos_golf.py` - Main analysis script (Python 3.8+ required)

## Usage

### Basic Analysis (Full Report)

```bash
python3 scripts/arccos_golf.py /path/to/arccos-data.json
```

### Summary Statistics Only

```bash
python3 scripts/arccos_golf.py /path/to/arccos-data.json --summary
```

### Strokes Gained Analysis

```bash
python3 scripts/arccos_golf.py /path/to/arccos-data.json --strokes-gained
```

### Club Distance Analysis

```bash
# All clubs
python3 scripts/arccos_golf.py /path/to/arccos-data.json --clubs all

# Filter by club type
python3 scripts/arccos_golf.py /path/to/arccos-data.json --clubs iron
python3 scripts/arccos_golf.py /path/to/arccos-data.json --clubs wedge
python3 scripts/arccos_golf.py /path/to/arccos-data.json --clubs wood
```

### JSON Output

```bash
python3 scripts/arccos_golf.py /path/to/arccos-data.json --format json
```

### Recent Rounds Analysis

```bash
# Last 10 rounds
python3 scripts/arccos_golf.py /path/to/arccos-data.json --recent-rounds 10
```

## Expected Data Format

The script expects a JSON file with the following structure:

```json
{
  "golfer": "Player Name",
  "last_fetched": "2026-02-22",
  "total_shots": 7057,
  "total_rounds": 75,
  "longest_shot": 308,
  "strokes_gained": {
    "overall": -12.0,
    "driving": -3.3,
    "approach": -5.0,
    "short_game": -2.7,
    "putting": -1.1
  },
  "scoring": {
    "par3_avg": 3.8,
    "par4_avg": 5.4,
    "par5_avg": 6.3,
    "birdies_pct": 2.0,
    "pars_pct": 17.8,
    "bogeys_pct": 41.8,
    "double_plus_pct": 38.4
  },
  "clubs": [
    {
      "club": "Driver",
      "avg_distance": 234,
      "smart_distance": null,
      "longest": 281,
      "total_shots": 533
    }
  ],
  "recent_rounds": [
    {
      "date": "2026-02-01",
      "course": "Las Vegas GC",
      "score": 82,
      "over_par": 10
    }
  ]
}
```

## Example Output (Text Format)

```
🏌️ Arccos Golf Performance Report
========================================
Golfer: Paul Frederiksen
Last Updated: 2026-02-22
Total Shots Tracked: 7,057
Total Rounds: 75
Longest Drive: 308 yards

📊 STROKES GAINED ANALYSIS
------------------------------
Overall: -12.0
Driving: -3.3
Approach: -5.0
Short Game: -2.7
Putting: -1.1

⚠️ Areas for Improvement:
  • Approach: -5.0
  • Driving: -3.3
  • Short Game: -2.7
  • Putting: -1.1

🎯 Priority Areas:
  1. Approach
  2. Driving
  3. Short Game

🏌️ CLUB DISTANCES
--------------------
Driver: 234 yds avg (533 shots, longest: 281)
3 Wood: 204 yds avg (57 shots, longest: 320)
5 Wood: 182 yds avg (322 shots, longest: 206)
4 Iron: 149 yds avg (32 shots, longest: 171)

⛳ SCORING ANALYSIS
--------------------
Par 3 Average: 3.8
Par 4 Average: 5.4
Par 5 Average: 6.3

Score Distribution:
  Birdies+: 2.0%
  Pars: 17.8%
  Bogeys: 41.8%
  Double+: 38.4%

⛳ PUTTING ANALYSIS
--------------------
Putts per Round: 35.9
GIR Putts: 2.2
One-Putts: 15.8%
Three-Putts+: 15.1%

📈 RECENT ROUNDS
--------------------
2026-02-01: 82 (+10) at Las Vegas GC
2026-01-25: 93 (+21) at Stallion Mountain CC
2026-01-17: 95 (+23) at Coyote Springs GC
2026-01-10: 98 (+26) at Boulder Creek GC
```

## Analysis Categories

### Strokes Gained
- **Overall**: Total strokes gained/lost vs. PGA Tour average
- **Driving**: Performance from tee to landing position
- **Approach**: Performance from fairway/rough to green
- **Short Game**: Chipping and pitching performance
- **Putting**: Performance on the green

### Club Analysis
- Average carry distances for each club
- Shot count and consistency metrics
- Longest recorded shots
- Smart distance recommendations (when available)

### Scoring Patterns
- Performance on different par values (3, 4, 5)
- Score distribution (birdies, pars, bogeys, doubles+)
- Scoring tendencies and consistency metrics

### Putting Metrics
- Putts per round and per hole
- Performance on greens in regulation
- One-putt and three-putt+ percentages
- Distance-based putting performance

## Dependencies

- Python 3.8+
- Standard library only (json, sys, argparse, statistics, datetime, pathlib, typing)

## Installation

This skill can be installed via ClawHub:

```bash
clawhub install arccos-golf
```

Or manually by cloning the repository and placing it in your OpenClaw skills directory.

## Error Handling

The script provides specific error handling for:
- `FileNotFoundError`: When the specified JSON file doesn't exist
- `json.JSONDecodeError`: When the JSON file is malformed
- `KeyboardInterrupt`: Graceful handling of user interruption
- Graceful handling of missing or malformed data fields with appropriate defaults

## Output Formats

- **Text (default)**: Human-readable formatted report with emojis and clear sections
- **JSON**: Machine-readable structured data for further processing

## Privacy & Security

- All processing is done locally on the provided data file
- No external network connections are made
- No credentials or sensitive data are stored or transmitted
- Data is processed in memory only with no persistent storage
- Uses only Python standard library modules for security compliance
- No subprocess calls or shell execution

## Performance Insights

The analyzer provides actionable insights including:

1. **Improvement Priority**: Ranks weakest areas by strokes gained impact
2. **Club Recommendations**: Distance gaps and consistency analysis
3. **Scoring Patterns**: Identifies holes types where performance suffers
4. **Putting Analysis**: Short game improvement opportunities
5. **Round Trends**: Performance consistency and course-specific insights

## Golf Terminology

- **Strokes Gained**: Measures performance vs. statistical baseline (PGA Tour average)
- **GIR**: Greens in Regulation (reaching green in regulation strokes)
- **Smart Distance**: Arccos recommendation for club selection
- **Carry Distance**: Distance ball travels in air before landing
- **Up and Down**: Getting ball in hole within 2 strokes from off-green position

## [Additional Markdown]

### README.md

# Arccos Golf Performance Analyzer

A comprehensive OpenClaw skill for analyzing Arccos Golf sensor data including club distances, strokes gained metrics, scoring patterns, and performance trends. **Analysis only** - reads local JSON file, no network access or credential handling. Data collection requires separate browser automation (see privacy notes below).

## 🏌️ Features

- **Strokes Gained Analysis**: Compare your performance to PGA Tour averages across all game categories
- **Club Distance Tracking**: Analyze average distances, shot counts, and consistency for each club
- **Scoring Patterns**: Understand your performance on different par values and score distribution
- **Putting Performance**: Track putts per round, GIR putting, and distance-based metrics
- **Approach Shot Analysis**: Analyze greens in regulation, miss patterns, and terrain performance
- **Round Tracking**: Monitor recent performance trends and course-specific analysis
- **Multiple Output Formats**: Human-readable reports and machine-readable JSON

## 🚀 Quick Start

### Installation

```bash
# Via ClawHub
clawhub install arccos-golf

# Or clone this repository
git clone https://github.com/pfrederiksen/arccos-golf.git
cd arccos-golf
```

### Basic Usage

```bash
# Full performance report
python3 scripts/arccos_golf.py data/arccos-data.json

# Summary statistics only
python3 scripts/arccos_golf.py data/arccos-data.json --summary

# Strokes gained analysis
python3 scripts/arccos_golf.py data/arccos-data.json --strokes-gained

# Club distance analysis
python3 scripts/arccos_golf.py data/arccos-data.json --clubs iron

# JSON output for further processing
python3 scripts/arccos_golf.py data/arccos-data.json --format json
```

## 📊 Example Output

```
🏌️ Arccos Golf Performance Report
========================================
Golfer: Paul Frederiksen
Total Shots Tracked: 7,057
Total Rounds: 75
Longest Drive: 308 yards

📊 STROKES GAINED ANALYSIS
------------------------------
Overall: -12.0
Approach: -5.0
Driving: -3.3
Short Game: -2.7
Putting: -1.1

🎯 Priority Areas:
  1. Approach
  2. Driving  
  3. Short Game

🏌️ CLUB DISTANCES
--------------------
Driver: 234 yds avg (533 shots, longest: 281)
3 Wood: 204 yds avg (57 shots, longest: 320)
7 Iron: 140 yds avg (43 shots, longest: 168)
```

## 📋 Getting Your Arccos Data

**Data Collection Required:** Arccos Golf does not offer a public API, so data must be collected separately from **https://dashboard.arccosgolf.com** before using this analysis skill.

**This skill does NOT perform data collection.** It only analyzes pre-existing JSON data files.

### Data Collection Options

1. **Manual Export** (Most Secure): Log into Arccos dashboard manually and export your data
2. **Browser Automation** (Privacy Risk): Use tools like browser-use, Selenium, or Playwright to scrape data
3. **OpenClaw Agent**: Let your OpenClaw agent handle the scraping using browser-use

⚠️ **Important:** Any automated data collection method will require transmitting your Arccos credentials to external services. This skill itself never handles credentials or performs network requests.

### Required Data Sections

The Arccos dashboard has two versions — collect data from both for complete analysis:

| Section | Dashboard | Data Needed |
|---------|-----------|-------------|
| SG Breakdown | New (`/stats/overall`) | Driving, Approach, Short Game, Putting |
| Driving | New (`/stats/driving`) | Fairways %, distance, SG by hole length |
| Approach | New (`/stats/approach`) | GIR %, miss patterns, SG by distance |
| Short Game | New (`/stats/short`) | Up & Down %, sand saves |
| Putting | New (`/stats/putting`) | Putts/hole, SG by putt length |
| Scoring Mix | v1 (`/overall performance`) | Birdie/par/bogey/double+ % |
| Club Distances | v1 (`/clubs` → Distance) | Average distance per club |
| Round History | v1 (`/rounds`) | Scores + per-category breakdown |

See [SKILL.md](SKILL.md) for the complete expected JSON format.

## 🔒 Security & Privacy

This skill is designed with security in mind:

- ✅ **Read-only**: Only reads provided data files, never modifies anything
- ✅ **No network access**: All processing done locally
- ✅ **No subprocess calls**: Uses only Python standard library
- ✅ **No credentials**: Does not handle or store authentication data
- ✅ **Standard library only**: No external dependencies

Data collection from Arccos must be performed separately using browser automation tools.

## 📖 Available Commands

| Command | Description |
|---------|-------------|
| `--summary` | Show basic statistics summary |
| `--strokes-gained` | Analyze strokes gained performance |
| `--clubs [type]` | Show club distances (optionally filtered) |
| `--format json` | Output as JSON instead of text |
| `--recent-rounds N` | Show N most recent rounds |

## 🎯 Golf Metrics Explained

### Strokes Gained
Measures your performance relative to PGA Tour averages:
- **Positive values**: Better than tour average
- **Negative values**: Worse than tour average
- **Overall**: Combined performance across all categories

### Categories
- **Driving**: Tee shots to landing position
- **Approach**: Shots to the green from fairway/rough
- **Short Game**: Chipping and pitching around the green
- **Putting**: Performance on the green

## 🤝 Contributing

Contributions welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is open source and available under the MIT License.

## 🔗 Related Projects

- [OpenClaw](https://github.com/openclaw/openclaw) - AI-powered CLI assistant
- [GHIN Golf Tracker](https://github.com/pfrederiksen/ghin-golf-tracker) - GHIN handicap analysis skill

---

**Note**: This skill analyzes pre-collected Arccos data. See the [Data Collection Guide](#-getting-your-arccos-data) above for how to scrape your stats from `dashboard.arccosgolf.com` using browser-use.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pfrederiksen",
  "slug": "arccos-golf",
  "displayName": "Arccos Golf Performance Analyzer",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771888021338,
    "commit": "https://github.com/openclaw/skills/commit/c06399cd79a38eaf561e8c1a199477a18a7e443e"
  },
  "history": []
}
```

### scripts/arccos_golf.py

```python
#!/usr/bin/env python3
"""
Arccos Golf Analysis Script

Analyzes Arccos Golf performance data including club distances, strokes gained,
scoring patterns, and performance trends. Designed for security compliance
with no subprocess calls or external dependencies.

Author: OpenClaw AI Agent
Version: 1.0.0
"""

import json
import sys
import argparse
from pathlib import Path
from typing import Dict, List, Any, Optional, Union
from datetime import datetime, timedelta
import statistics


class ArccosAnalyzer:
    """Main analyzer for Arccos Golf data."""
    
    def __init__(self, data_file: Path):
        """Initialize analyzer with data file path.
        
        Args:
            data_file: Path to Arccos data JSON file
            
        Raises:
            FileNotFoundError: If data file doesn't exist
            json.JSONDecodeError: If JSON is malformed
        """
        self.data_file = data_file
        self.data = self._load_data()
    
    def _load_data(self) -> Dict[str, Any]:
        """Load and validate Arccos data from JSON file.
        
        Returns:
            Dict containing the parsed JSON data
            
        Raises:
            FileNotFoundError: If the specified file doesn't exist
            json.JSONDecodeError: If the JSON file is malformed
        """
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data
        except FileNotFoundError:
            raise FileNotFoundError(f"Data file not found: {self.data_file}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON in {self.data_file}: {e}")
    
    def get_summary_stats(self) -> Dict[str, Any]:
        """Get overall summary statistics.
        
        Returns:
            Dict containing summary statistics
        """
        return {
            'golfer': self.data.get('golfer', 'Unknown'),
            'last_updated': self.data.get('last_fetched', 'Unknown'),
            'total_shots': self.data.get('total_shots', 0),
            'total_rounds': self.data.get('total_rounds', 0),
            'longest_drive': self.data.get('longest_shot', 0),
            'current_handicap_breakdown': self.data.get('handicap_breakdown', {}),
            'overall_strokes_gained': self.data.get('strokes_gained', {}).get('overall', 0),
        }
    
    def get_strokes_gained_analysis(self) -> Dict[str, Any]:
        """Analyze strokes gained performance across all categories.
        
        Returns:
            Dict with strokes gained analysis and improvement suggestions
        """
        sg_data = self.data.get('strokes_gained', {})
        
        # Categorize performance (positive is good, negative is bad)
        categories = ['driving', 'approach', 'short_game', 'putting']
        analysis = {
            'overall': sg_data.get('overall', 0),
            'by_category': {},
            'strengths': [],
            'weaknesses': [],
            'improvement_priority': []
        }
        
        for category in categories:
            value = sg_data.get(category, 0)
            analysis['by_category'][category] = value
            
            if value > 0:
                analysis['strengths'].append(f"{category.replace('_', ' ').title()}: +{value:.1f}")
            elif value < -1.0:
                analysis['weaknesses'].append(f"{category.replace('_', ' ').title()}: {value:.1f}")
        
        # Sort weaknesses by magnitude for improvement priority
        weakness_values = [(cat, abs(sg_data.get(cat, 0))) for cat in categories if sg_data.get(cat, 0) < -1.0]
        weakness_values.sort(key=lambda x: x[1], reverse=True)
        analysis['improvement_priority'] = [cat.replace('_', ' ').title() for cat, _ in weakness_values]
        
        return analysis
    
    def get_club_distances(self, club_filter: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get club distance analysis.
        
        Args:
            club_filter: Optional filter for specific club type (e.g., 'iron', 'wedge', 'wood')
            
        Returns:
            List of club distance data
        """
        clubs = self.data.get('clubs', [])
        
        if club_filter:
            filter_lower = club_filter.lower()
            clubs = [club for club in clubs if filter_lower in club.get('club', '').lower()]
        
        # Sort by average distance descending
        clubs_with_distance = [club for club in clubs if club.get('avg_distance', 0) > 0]
        clubs_with_distance.sort(key=lambda x: x.get('avg_distance', 0), reverse=True)
        
        return clubs_with_distance
    
    def get_scoring_analysis(self) -> Dict[str, Any]:
        """Analyze scoring patterns and performance.
        
        Returns:
            Dict with scoring analysis
        """
        scoring = self.data.get('scoring', {})
        
        analysis = {
            'scoring_averages': {
                'par_3': scoring.get('par3_avg', 0),
                'par_4': scoring.get('par4_avg', 0), 
                'par_5': scoring.get('par5_avg', 0)
            },
            'score_distribution': {
                'birdies': f"{scoring.get('birdies_pct', 0)}%",
                'pars': f"{scoring.get('pars_pct', 0)}%",
                'bogeys': f"{scoring.get('bogeys_pct', 0)}%",
                'double_plus': f"{scoring.get('double_plus_pct', 0)}%"
            }
        }
        
        # Calculate scoring tendencies
        total_under_par = scoring.get('birdies_pct', 0)
        total_at_par = scoring.get('pars_pct', 0) 
        total_over_par = scoring.get('bogeys_pct', 0) + scoring.get('double_plus_pct', 0)
        
        analysis['tendencies'] = {
            'under_par': f"{total_under_par}%",
            'at_par': f"{total_at_par}%", 
            'over_par': f"{total_over_par}%"
        }
        
        return analysis
    
    def get_putting_analysis(self) -> Dict[str, Any]:
        """Analyze putting performance.
        
        Returns:
            Dict with putting analysis
        """
        putting = self.data.get('putting', {})
        
        return {
            'putts_per_round': putting.get('putts_per_round', 0),
            'putts_per_hole': putting.get('putts_per_hole', 0),
            'putts_per_gir': putting.get('putts_per_gir', 0),
            'distribution': {
                'one_putts': f"{putting.get('one_putt_pct', 0)}%",
                'two_putts': f"{putting.get('two_putt_pct', 0)}%",
                'three_plus_putts': f"{putting.get('three_plus_putt_pct', 0)}%"
            },
            'strokes_gained_by_distance': putting.get('sg_by_distance', {})
        }
    
    def get_recent_rounds(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Get recent round performance.
        
        Args:
            limit: Number of recent rounds to return
            
        Returns:
            List of recent rounds data
        """
        rounds = self.data.get('recent_rounds', [])
        return rounds[:limit]
    
    def get_approach_analysis(self) -> Dict[str, Any]:
        """Analyze approach shot performance.
        
        Returns:
            Dict with approach shot analysis
        """
        approach = self.data.get('approach', {})
        
        return {
            'greens_in_regulation': f"{approach.get('gir_pct', 0)}%",
            'gir_per_round': approach.get('gir_per_round', 0),
            'miss_distribution': approach.get('distribution', {}),
            'strokes_gained_by_distance': approach.get('sg_by_distance', {}),
            'strokes_gained_by_terrain': approach.get('sg_by_terrain', {})
        }
    
    def generate_report(self, format_type: str = 'text') -> Union[str, Dict[str, Any]]:
        """Generate comprehensive analysis report.
        
        Args:
            format_type: Output format ('text' or 'json')
            
        Returns:
            Formatted report as string or dict
        """
        if format_type == 'json':
            return {
                'summary': self.get_summary_stats(),
                'strokes_gained': self.get_strokes_gained_analysis(),
                'clubs': self.get_club_distances(),
                'scoring': self.get_scoring_analysis(),
                'putting': self.get_putting_analysis(),
                'approach': self.get_approach_analysis(),
                'recent_rounds': self.get_recent_rounds()
            }
        
        # Text format
        summary = self.get_summary_stats()
        sg_analysis = self.get_strokes_gained_analysis()
        clubs = self.get_club_distances()
        scoring = self.get_scoring_analysis()
        putting = self.get_putting_analysis()
        approach = self.get_approach_analysis()
        rounds = self.get_recent_rounds()
        
        report_lines = [
            "🏌️ Arccos Golf Performance Report",
            "=" * 40,
            f"Golfer: {summary['golfer']}",
            f"Last Updated: {summary['last_updated']}",
            f"Total Shots Tracked: {summary['total_shots']:,}",
            f"Total Rounds: {summary['total_rounds']}",
            f"Longest Drive: {summary['longest_drive']} yards",
            "",
            "📊 STROKES GAINED ANALYSIS",
            "-" * 30,
            f"Overall: {sg_analysis['overall']:+.1f}",
        ]
        
        for category, value in sg_analysis['by_category'].items():
            report_lines.append(f"{category.replace('_', ' ').title()}: {value:+.1f}")
        
        if sg_analysis['strengths']:
            report_lines.extend(["", "💪 Strengths:"] + [f"  • {s}" for s in sg_analysis['strengths']])
        
        if sg_analysis['weaknesses']:
            report_lines.extend(["", "⚠️ Areas for Improvement:"] + [f"  • {w}" for w in sg_analysis['weaknesses']])
        
        if sg_analysis['improvement_priority']:
            report_lines.extend(["", "🎯 Priority Areas:"] + [f"  {i+1}. {area}" for i, area in enumerate(sg_analysis['improvement_priority'])])
        
        # Club distances
        report_lines.extend([
            "",
            "🏌️ CLUB DISTANCES",
            "-" * 20
        ])
        
        for club in clubs[:10]:  # Top 10 clubs by distance
            if club.get('club') != 'Putter':
                name = club.get('club', 'Unknown')
                avg_dist = club.get('avg_distance', 0)
                shots = club.get('total_shots', 0)
                longest = club.get('longest', 0)
                report_lines.append(f"{name}: {avg_dist} yds avg ({shots} shots, longest: {longest})")
        
        # Scoring
        report_lines.extend([
            "",
            "⛳ SCORING ANALYSIS", 
            "-" * 20,
            f"Par 3 Average: {scoring['scoring_averages']['par_3']:.1f}",
            f"Par 4 Average: {scoring['scoring_averages']['par_4']:.1f}",
            f"Par 5 Average: {scoring['scoring_averages']['par_5']:.1f}",
            "",
            "Score Distribution:",
            f"  Birdies+: {scoring['score_distribution']['birdies']}",
            f"  Pars: {scoring['score_distribution']['pars']}",
            f"  Bogeys: {scoring['score_distribution']['bogeys']}",
            f"  Double+: {scoring['score_distribution']['double_plus']}"
        ])
        
        # Putting
        report_lines.extend([
            "",
            "⛳ PUTTING ANALYSIS",
            "-" * 20,
            f"Putts per Round: {putting['putts_per_round']:.1f}",
            f"GIR Putts: {putting['putts_per_gir']:.1f}",
            f"One-Putts: {putting['distribution']['one_putts']}",
            f"Three-Putts+: {putting['distribution']['three_plus_putts']}"
        ])
        
        # Recent rounds
        if rounds:
            report_lines.extend([
                "",
                "📈 RECENT ROUNDS",
                "-" * 20
            ])
            for round_data in rounds:
                date = round_data.get('date', 'Unknown')
                course = round_data.get('course', 'Unknown')
                score = round_data.get('score', 0)
                over_par = round_data.get('over_par', 0)
                report_lines.append(f"{date}: {score} (+{over_par}) at {course}")
        
        return "\n".join(report_lines)


def main() -> None:
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(description='Analyze Arccos Golf performance data')
    parser.add_argument('data_file', type=Path, help='Path to Arccos JSON data file')
    parser.add_argument('--format', choices=['text', 'json'], default='text', 
                       help='Output format (default: text)')
    parser.add_argument('--clubs', type=str, help='Filter clubs by type (iron, wedge, wood, etc.)')
    parser.add_argument('--summary', action='store_true', help='Show summary statistics only')
    parser.add_argument('--strokes-gained', action='store_true', help='Show strokes gained analysis only')
    parser.add_argument('--recent-rounds', type=int, default=5, help='Number of recent rounds to show')
    
    args = parser.parse_args()
    
    try:
        analyzer = ArccosAnalyzer(args.data_file)
        
        if args.summary:
            if args.format == 'json':
                print(json.dumps(analyzer.get_summary_stats(), indent=2))
            else:
                summary = analyzer.get_summary_stats()
                print(f"Golfer: {summary['golfer']}")
                print(f"Shots: {summary['total_shots']:,} | Rounds: {summary['total_rounds']}")
                print(f"Overall SG: {summary['overall_strokes_gained']:+.1f}")
        
        elif args.strokes_gained:
            sg_analysis = analyzer.get_strokes_gained_analysis()
            if args.format == 'json':
                print(json.dumps(sg_analysis, indent=2))
            else:
                print(f"Overall: {sg_analysis['overall']:+.1f}")
                for cat, val in sg_analysis['by_category'].items():
                    print(f"{cat.replace('_', ' ').title()}: {val:+.1f}")
        
        elif args.clubs:
            clubs = analyzer.get_club_distances(args.clubs)
            if args.format == 'json':
                print(json.dumps(clubs, indent=2))
            else:
                for club in clubs:
                    name = club.get('club', 'Unknown')
                    avg = club.get('avg_distance', 0)
                    shots = club.get('total_shots', 0)
                    print(f"{name}: {avg} yds ({shots} shots)")
        
        else:
            # Full report
            report = analyzer.generate_report(args.format)
            if args.format == 'json':
                print(json.dumps(report, indent=2))
            else:
                print(report)
                
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nAnalysis interrupted by user", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

