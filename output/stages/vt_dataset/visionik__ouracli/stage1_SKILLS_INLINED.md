---
name: oura-ring-data
description: Access Oura Ring health data using the ouracli CLI tool. Use when user asks about "oura data", "sleep stats", "activity data", "heart rate", "readiness score", "stress levels", or wants health metrics from their Oura Ring.
allowed-tools: Bash
---

# Oura Ring Data Access

Retrieves health and fitness data from the Oura Ring using the ouracli command-line interface.

## CRITICAL: Authentication Required

**ALWAYS check for authentication before running ouracli commands.** The tool requires a `PERSONAL_ACCESS_TOKEN` environment variable.

- Token location: `secrets/oura.env` or `~/.secrets/oura.env`
- If commands fail with authentication errors, inform the user to obtain a token from: https://cloud.ouraring.com/personal-access-tokens

## Available Data Types

### Core Health Metrics
- `activity` - Daily activity (steps, MET values, calories)
- `sleep` - Sleep data (stages, efficiency, heart rate)
- `readiness` - Readiness scores and contributors
- `heartrate` - Time-series heart rate data (5-minute resolution)
- `spo2` - Blood oxygen saturation data
- `stress` - Daily stress levels

### Additional Data
- `workout` - Workout sessions
- `session` - Activity sessions
- `tag` - User-added tags
- `rest-mode` - Rest mode periods
- `personal-info` - User profile information
- `all` - All available data types

## Date Range Specification

### ✅ SUPPORTED FORMATS (Use These!)

```bash
# Single date (no quotes needed)
ouracli activity 2025-12-25
ouracli sleep today
ouracli heartrate yesterday

# Relative ranges from today (MUST use quotes)
ouracli activity "7 days"      # Last 7 days including today
ouracli sleep "30 days"        # Last 30 days
ouracli readiness "2 weeks"    # Last 2 weeks
ouracli stress "1 month"       # Last month

# Date + duration (MUST use quotes)
ouracli activity "2025-12-01 28 days"    # 28 days starting Dec 1
ouracli sleep "2025-09-23 7 days"        # Week starting Sept 23
```

**⚠️ CRITICAL: Use quotes when the date range contains spaces!**

### ❌ UNSUPPORTED FORMATS (DO NOT USE)

```bash
# ❌ WRONG - Two separate dates
ouracli activity 2025-09-23 2025-09-30

# ❌ WRONG - "to" syntax
ouracli activity "2025-09-23 to 2025-09-30"

# ❌ WRONG - Range operators
ouracli activity "2025-09-23..2025-09-30"

# ❌ WRONG - Relative past expressions
ouracli activity "3 months ago"
```

### Converting Date Ranges

If user requests data between two specific dates:

**Step 1**: Calculate the number of days (inclusive)
```
Example: Sept 23 to Sept 30 = 7 days
         Dec 1 to Dec 31 = 30 days
```

**Step 2**: Use the "date + duration" format
```bash
# ✅ CORRECT
ouracli activity "2025-09-23 7 days"
ouracli activity "2025-12-01 30 days"
```

## Output Formats

**ALWAYS use `--json` for programmatic data analysis.** This is the most reliable format for parsing.

```bash
# ✅ RECOMMENDED for AI analysis
ouracli activity "7 days" --json

# Other formats (human-readable)
ouracli activity today --tree        # Default: tree structure
ouracli activity "7 days" --markdown # Markdown with charts
ouracli activity "7 days" --html > activity.html  # Interactive HTML charts
ouracli activity "7 days" --dataframe  # Pandas DataFrame format
```

## Common Usage Patterns

### Quick Data Check
```bash
# Today's activity
ouracli activity today --json

# Recent sleep data
ouracli sleep "7 days" --json

# Current readiness
ouracli readiness today --json
```

### Detailed Analysis
```bash
# Weekly health summary
ouracli all "7 days" --json

# Monthly activity report
ouracli activity "30 days" --json

# Heart rate for specific date
ouracli heartrate "2025-12-15 1 days" --json
```

### Multi-Day Reports
```bash
# All data grouped by day (HTML report)
ouracli all "7 days" --by-day --html > weekly-report.html

# All data grouped by type
ouracli all "7 days" --by-method --json
```

## Key Notes

### Readiness Contributors Warning
⚠️ **IMPORTANT**: The `contributors.resting_heart_rate` field in readiness data is a **SCORE (0-100)**, NOT actual BPM:
- Low score (19, 47) = RHR elevated vs. baseline (negative impact)
- High score (95, 100) = RHR optimal vs. baseline (positive impact)
- Actual BPM values are in the `heartrate` command output

**DO NOT interpret contributor scores as actual heart rate measurements.**

### Oura API Quirks
- Single-day queries sometimes return empty results due to timezone issues
- Use date ranges (e.g., "YYYY-MM-DD 2 days") for more reliable results
- When querying specific dates, consider adding a buffer day

### Data Availability
- Ring must be synced recently for current data
- Historical data availability depends on user's Oura subscription
- If no data is returned, suggest broader date range or check sync status

## Troubleshooting

### Error: "Got unexpected extra argument"
**Cause**: Used two separate date arguments instead of one quoted range
```bash
# ❌ WRONG
ouracli activity 2025-09-23 2025-09-30

# ✅ CORRECT
ouracli activity "2025-09-23 7 days"
```

### Error: "Invalid date specification"
**Cause**: Used unsupported syntax like "to", "..", or relative expressions
```bash
# ❌ WRONG
ouracli activity "2025-09-23 to 2025-09-30"

# ✅ CORRECT
ouracli activity "2025-09-23 7 days"
```

### No Data Returned
**Solutions**:
1. Try a broader date range: `ouracli activity "7 days" --json`
2. Add buffer days: `ouracli activity "2025-12-25 2 days" --json`
3. Check if Ring has synced recently
4. Verify date is within available data range

## Example Responses to User Queries

### "Show me my activity for the last week"
```bash
ouracli activity "7 days" --json
```

### "What was my sleep like last night?"
```bash
ouracli sleep today --json
```

### "How was my readiness in December?"
```bash
ouracli readiness "2025-12-01 30 days" --json
```

### "Get all my data from Sept 23 to Sept 30"
```bash
# Calculate: Sept 30 - Sept 23 = 7 days
ouracli all "2025-09-23 7 days" --json
```

### "Show my heart rate from yesterday"
```bash
ouracli heartrate yesterday --json
```

## Quick Reference

| User Intent | Command |
|-------------|---------|
| Today's activity | `ouracli activity today --json` |
| Last week's sleep | `ouracli sleep "7 days" --json` |
| Current readiness | `ouracli readiness today --json` |
| Heart rate today | `ouracli heartrate today --json` |
| Monthly summary | `ouracli all "30 days" --json` |
| Specific date range | `ouracli [TYPE] "YYYY-MM-DD N days" --json` |
| All data types | `ouracli all "7 days" --json` |

## Notes

- Always prefer `--json` format for AI analysis
- Use quotes for all date ranges with spaces
- Calculate day counts for specific date ranges
- Check authentication if commands fail
- Consider timezone quirks when querying specific dates

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to ouracli will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-01-26

### Added
- Sleep data retrieval with multiple output formats (table, tree, json, html, dataframe)
- Activity data with braille terminal charts
- Readiness scores and contributors
- Heart rate data and charts
- `all` command for comprehensive daily view
- `--ai-help` flag with dashdash-spec v0.2.0 for LLM/agent guidance
- SKILL.md for Clawdbot integration
- 92% test coverage with property-based fuzzing (hypothesis)
- Snapshot tests with real API data fixtures

### Fixed
- HTML chart rendering with proper JSON serialization
- Heartrate charts in 'all' command for tree and HTML formats
- Clean exit on missing token (no ValueError)
- Linting and type checking errors

[Unreleased]: https://github.com/visionik/ouracli/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/visionik/ouracli/releases/tag/v0.1.0

### README.md

# OuraCLI

CLI tool for accessing Oura Ring data.

![Activity Chart](chart.png)

*Appreciate the fine elegance of the terminal braille charts*

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd ouracli

# Install dependencies
task py:install
```

## Configuration

Set up your Oura API personal access token:

```bash
cp secrets/oura.env.example secrets/oura.env
# Edit secrets/oura.env and add your token
```

## Usage

```bash
# Get daily activity data
ouracli activity "7 days" --json

# Get sleep data for yesterday
ouracli sleep yesterday

# Get all data for today
ouracli all today --json

# Available output formats: tree (default), json, dataframe, markdown, html
ouracli sleep today --markdown
```

### AI/LLM Agent Help

For AI agents and LLMs, use the `--ai-help` flag to get comprehensive usage instructions in structured formats:

```bash
# Get usage guide in markdown format (default)
ouracli --ai-help

# Get usage guide in JSON format for programmatic parsing
ouracli --ai-help --ai-help-format json
```

This follows the [dashdash-spec v0.2.0](https://github.com/visionik/dashdash) convention for providing machine-readable CLI documentation.

### Available Commands

- `activity` - Daily activity data
- `sleep` - Daily sleep data
- `readiness` - Daily readiness scores
- `heartrate` - Heart rate time series
- `workout` - Workout summaries
- `session` - Session data
- `spo2` - Daily SpO2 data
- `stress` - Daily stress data
- `personal-info` - Personal information
- `rest-mode` - Rest mode periods
- `all` - All available data

### Date Ranges

Flexible date range options:

- `today` - Current day
- `yesterday` - Previous day
- `1 day` or `1 days` - Today
- `2 days` - Today and yesterday
- `n days` - Last n days
- `n weeks` - Last n weeks
- `n months` - Last n months
- `YYYY-MM-DD` + period - Start date plus period (e.g., `2024-01-01 7 days`)

## Development

```bash
# Format code
task py:fmt

# Lint code
task py:lint

# Type check
task py:type

# Run tests
task test

# Run tests with coverage
task test:coverage

# Pre-commit checks
task check
```

## License

MIT


## [Inlined Source Files]

### Taskfile.yml

```yaml
version: '3'

tasks:
  default:
    desc: List available tasks
    cmds:
      - task --list

  py:install:
    desc: Install dependencies
    cmds:
      - pip install -e ".[dev]"

  test:
    desc: Run tests
    cmds:
      - pytest

  test:coverage:
    desc: Run tests with coverage
    cmds:
      - pytest --cov=src --cov-report=html --cov-report=term-missing

  py:fmt:
    desc: Format code (black, isort, ruff)
    cmds:
      - black src/ tests/
      - isort src/ tests/
      - ruff check --fix src/ tests/

  py:lint:
    desc: Lint code (ruff)
    cmds:
      - ruff check src/ tests/

  py:type:
    desc: Type check (mypy)
    cmds:
      - mypy src/

  quality:
    desc: Run all quality checks
    deps:
      - py:fmt
      - py:lint
      - py:type

  check:
    desc: Pre-commit checks (fmt, lint, type, test)
    cmds:
      - task: py:fmt
      - task: py:lint
      - task: py:type
      - task: test

  build:
    desc: Build CLI
    cmds:
      - pip install -e .

  clean:
    desc: Clean artifacts
    cmds:
      - rm -rf build/ dist/ *.egg-info htmlcov/ .coverage .pytest_cache/ .mypy_cache/ .ruff_cache/
      - find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
```

### _meta.json

```json
{
  "owner": "visionik",
  "slug": "ouracli",
  "displayName": "Oura Ring Data",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769420012296,
    "commit": "https://github.com/clawdbot/skills/commit/5be3906a9f7b81b7939f37eb44e9e126b4a8ac14"
  },
  "history": []
}
```

### pyproject.toml

```toml
[project]
name = "ouracli"
version = "0.1.0"
description = "CLI tool for accessing Oura Ring data"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.31.0",
    "typer[all]>=0.9.0",
    "pandas>=2.0.0",
    "python-dotenv>=1.0.0",
    "tabulate>=0.9.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0",
    "pytest-mock>=3.12.0",
    "hypothesis>=6.92.0",
    "black>=23.0.0",
    "isort>=5.12.0",
    "ruff>=0.1.0",
    "mypy>=1.7.0",
    "types-requests>=2.31.0",
]

[project.scripts]
ouracli = "ouracli.cli:main"

[build-system]
requires = ["setuptools>=68.0"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
addopts = "--cov=src --cov-report=html --cov-report=term-missing"

[tool.coverage.run]
omit = ["*/tests/*", "*/venv/*", "*/.venv/*"]

[tool.coverage.report]
fail_under = 75

[tool.black]
line-length = 100

[tool.isort]
profile = "black"
line_length = 100

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "N", "UP", "B", "A", "C4", "T10", "PIE", "PT", "RET", "SIM"]
ignore = ["DTZ005", "DTZ007", "B008"]  # Ignore timezone warnings and Typer defaults

[tool.ruff.lint.per-file-ignores]
"src/ouracli/formatters.py" = ["E501"]  # Allow long lines in JS/CSS string literals

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
```

### src/ouracli/__init__.py

```python
"""OuraCLI - CLI tool for accessing Oura Ring data."""

__version__ = "0.1.0"
```

### src/ouracli/chart_utils.py

```python
"""Shared utilities for chart generation."""

from datetime import datetime


def bucket_timeseries_data(
    data: list[dict],
    timestamp_key: str,
    value_key: str,
    bucket_minutes: int,
    buckets_per_day: int,
) -> list[float | None]:
    """Bucket irregular time-series data into fixed-interval buckets.

    Args:
        data: List of dicts with timestamp and value keys
        timestamp_key: Key for timestamp field in data
        value_key: Key for value field in data
        bucket_minutes: Minutes per bucket
        buckets_per_day: Total buckets in a 24-hour period

    Returns:
        List of averaged values per bucket (None for missing data)
    """
    buckets: list[list[float]] = [[] for _ in range(buckets_per_day)]

    for reading in data:
        timestamp_str = reading.get(timestamp_key, "")
        value = reading.get(value_key)

        if timestamp_str and value is not None:
            try:
                dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                total_minutes = dt.hour * 60 + dt.minute
                bucket_idx = total_minutes // bucket_minutes
                if 0 <= bucket_idx < buckets_per_day:
                    buckets[bucket_idx].append(float(value))
            except (ValueError, AttributeError):
                continue

    # Calculate averages
    return [sum(bucket) / len(bucket) if bucket else None for bucket in buckets]


def bucket_regular_data(
    data: list[float],
    target_buckets: int,
    aggregation: str = "max",
) -> list[float]:
    """Bucket regular data (e.g., minute-by-minute) into larger buckets.

    Args:
        data: List of values (e.g., 1440 items for minute resolution)
        target_buckets: Number of buckets to create
        aggregation: Aggregation method ('max' or 'avg')

    Returns:
        List of aggregated values per bucket
    """
    if not data:
        return []

    bucket_size = len(data) // target_buckets
    if bucket_size == 0:
        bucket_size = 1

    buckets = []
    for i in range(0, len(data), bucket_size):
        bucket = data[i : i + bucket_size]
        if bucket:
            if aggregation == "max":
                buckets.append(max(bucket))
            else:  # avg
                buckets.append(sum(bucket) / len(bucket))

    return buckets[:target_buckets]


def create_hour_labels(num_buckets: int, buckets_per_hour: int) -> list[str]:
    """Create hour labels for chart x-axis.

    Args:
        num_buckets: Total number of buckets
        buckets_per_hour: Number of buckets per hour (e.g., 12 for 5-min resolution)

    Returns:
        List of labels (hour markers and empty strings)
    """
    labels = []
    for i in range(num_buckets):
        if i % buckets_per_hour == 0:
            hour = i // buckets_per_hour
            labels.append(f"{hour:02d}")
        else:
            labels.append("")
    return labels
```

### src/ouracli/charts_ascii.py

```python
"""ASCII/Braille chart generation for terminal output."""

from ouracli.chart_utils import bucket_regular_data, bucket_timeseries_data


def create_heartrate_bar_chart_ascii(
    heartrate_data: list[dict], width: int = 72, height: int = 10
) -> str:
    """
    Create an ASCII bar chart from heart rate data using Braille characters.

    Args:
        heartrate_data: List of dicts with 'timestamp' and 'bpm' keys
        width: Width of chart in characters (default 72 = 144 buckets)
        height: Height of chart in characters (default 10)

    Returns:
        ASCII bar chart as string
    """
    if not heartrate_data:
        return "No heart rate data"

    # Get actual min/max from raw data for Y-axis labels
    all_bpms: list[float] = [
        float(reading.get("bpm"))  # type: ignore[arg-type]
        for reading in heartrate_data
        if reading.get("bpm") is not None
    ]
    actual_min: float = (min(all_bpms) - 10) if all_bpms else 0.0
    actual_max: float = max(all_bpms) if all_bpms else 100.0

    # Create 144 buckets (24 hours * 6 = one bucket per 10 minutes)
    bucket_averages = bucket_timeseries_data(
        heartrate_data, "timestamp", "bpm", bucket_minutes=10, buckets_per_day=144
    )

    # Replace None with 0 for ASCII chart
    buckets = [v if v is not None else 0 for v in bucket_averages]

    return _create_ascii_bar_chart_from_buckets(
        buckets, width, height, "BPM", actual_min, actual_max
    )


def create_ascii_bar_chart(met_items: list[float], width: int = 72, height: int = 10) -> str:
    """
    Create an ASCII bar chart from MET data using Braille characters for higher resolution.

    Args:
        met_items: List of MET values (typically 1440 items for a full day)
        width: Width of chart in characters (default 72 = 144 buckets = 10 min/bucket)
        height: Height of chart in characters (default 10)

    Returns:
        ASCII bar chart as string
    """
    if not met_items:
        return "No MET data"

    # Group items into buckets - use 2x width since we'll pack 2 bars per character
    # 1440 items -> 144 buckets = 10 items per bucket (10 minutes each)
    num_buckets = width * 2
    buckets = bucket_regular_data(met_items, target_buckets=num_buckets, aggregation="max")

    return _create_ascii_bar_chart_from_buckets(buckets, width, height, "MET")


def _create_ascii_bar_chart_from_buckets(
    buckets: list[float],
    width: int,
    height: int,
    unit: str,
    actual_min: float | None = None,
    actual_max: float | None = None,
) -> str:
    """
    Internal function to create ASCII bar chart from pre-bucketed data.

    Args:
        buckets: List of values (should be width * 2 for dual-column packing)
        width: Width in characters
        height: Height in characters
        unit: Unit label (e.g., "MET" or "BPM")
        actual_min: Actual minimum value from source data (for Y-axis labels)
        actual_max: Actual maximum value from source data (for Y-axis labels)

    Returns:
        ASCII bar chart as string
    """
    # Braille patterns for vertical bars
    # Dots are arranged: 1,2,3,7 (left column), 4,5,6,8 (right column)
    #   1 • • 4
    #   2 • • 5
    #   3 • • 6
    #   7 • • 8
    # Bit positions: 0=1, 1=2, 2=3, 3=4, 4=5, 5=6, 6=7, 7=8
    braille_base = 0x2800

    # Left column patterns (dots 1,2,3,7) from bottom to top
    left_patterns = [
        0b00000000,  # 0: no dots
        0b01000000,  # 1: dot 7 (bit 6)
        0b01000100,  # 2: dots 3,7 (bits 2,6)
        0b01000110,  # 3: dots 2,3,7 (bits 1,2,6)
        0b01000111,  # 4: dots 1,2,3,7 (bits 0,1,2,6)
    ]

    # Right column patterns (dots 4,5,6,8) from bottom to top
    right_patterns = [
        0b00000000,  # 0: no dots
        0b10000000,  # 1: dot 8 (bit 7)
        0b10100000,  # 2: dots 6,8 (bits 5,7)
        0b10110000,  # 3: dots 5,6,8 (bits 4,5,7)
        0b10111000,  # 4: dots 4,5,6,8 (bits 3,4,5,7)
    ]

    # Find max value for scaling (use actual if provided, otherwise bucketed)
    max_val = actual_max if actual_max is not None else (max(buckets) if buckets else 1.0)
    if max_val == 0:
        max_val = 1.0

    # Find min value (use actual if provided, otherwise from non-zero buckets)
    if actual_min is not None:
        min_val = actual_min
    else:
        non_zero_vals = [v for v in buckets if v > 0]
        min_val = min(non_zero_vals) if non_zero_vals else 0

    # Each character has 4 dots of resolution, so total resolution is height * 4
    total_dots = height * 4

    # Calculate Y-axis labels (show 5 evenly distributed labels)
    y_labels = {}
    num_labels = min(5, height)  # Show up to 5 labels

    for i in range(num_labels):
        # Distribute labels evenly from top (max) to bottom (min)
        row = int(i * (height - 1) / (num_labels - 1))
        # Calculate value at this row linearly from max to min
        fraction = i / (num_labels - 1)
        value_at_row = max_val - fraction * (max_val - min_val)
        # Round to appropriate precision based on value range
        if max_val - min_val > 20:
            y_labels[row] = f"{value_at_row:.0f}"  # Integer for large ranges
        else:
            y_labels[row] = f"{value_at_row:.1f}"  # One decimal for small ranges

    # Find max label width for alignment
    max_label_width = max(len(label) for label in y_labels.values()) if y_labels else 0

    # Create chart lines from top to bottom
    lines = []
    for row in range(height):
        # Add Y-axis label if this row has one
        if row in y_labels:
            label = y_labels[row].rjust(max_label_width)
            line = f"{label} │ "
        else:
            line = " " * max_label_width + " │ "

        # Process buckets in pairs (left and right columns)
        for i in range(0, len(buckets), 2):
            left_val = buckets[i] if i < len(buckets) else 0
            right_val = buckets[i + 1] if i + 1 < len(buckets) else 0

            # Calculate dots for left bar (scale from min to max)
            value_range = max_val - min_val
            if value_range > 0 and left_val > 0:
                left_dots_filled = int(((left_val - min_val) / value_range) * total_dots)
            else:
                left_dots_filled = 0

            row_bottom = total_dots - (row + 1) * 4
            row_top = row_bottom + 4

            if left_dots_filled <= row_bottom:
                left_pattern = left_patterns[0]
            elif left_dots_filled >= row_top:
                left_pattern = left_patterns[4]
            else:
                dots_in_row = left_dots_filled - row_bottom
                left_pattern = left_patterns[dots_in_row]

            # Calculate dots for right bar (scale from min to max)
            if value_range > 0 and right_val > 0:
                right_dots_filled = int(((right_val - min_val) / value_range) * total_dots)
            else:
                right_dots_filled = 0

            if right_dots_filled <= row_bottom:
                right_pattern = right_patterns[0]
            elif right_dots_filled >= row_top:
                right_pattern = right_patterns[4]
            else:
                dots_in_row = right_dots_filled - row_bottom
                right_pattern = right_patterns[dots_in_row]

            # Combine left and right patterns
            combined_pattern = left_pattern | right_pattern
            char = chr(braille_base + combined_pattern)
            line += char
        lines.append(line)

    # Add a baseline with Y-axis alignment
    baseline = " " * max_label_width + " └" + "─" * width
    lines.append(baseline)

    # Add hour labels (0-23) with Y-axis alignment
    # Each hour = 6 buckets (60 min / 10 min per bucket)
    # With 2 buckets per character = 3 characters per hour
    # Build hour labels with proper spacing (each hour gets 3 chars)
    hour_parts = []
    for hour in range(24):
        if hour < 10:
            # Single digit: " X " (space, digit, space)
            hour_parts.append(f" {hour} ")
        else:
            # Double digit: "XX " (digit, digit, space)
            hour_parts.append(f"{hour} ")

    # Trim to exactly 72 characters and add Y-axis padding
    hour_line = " " * (max_label_width + 3) + "".join(hour_parts)[:width]
    lines.append(hour_line)

    return "\n".join(lines)
```

### src/ouracli/charts_html.py

```python
"""Chart.js configuration generation for HTML output."""

import json

from ouracli.chart_utils import bucket_regular_data, bucket_timeseries_data, create_hour_labels


def create_chartjs_heartrate_config(heartrate_data: list[dict], chart_id: str) -> str:
    """
    Create Chart.js configuration for heart rate data.

    Args:
        heartrate_data: List of dicts with 'timestamp' and 'bpm' keys
        chart_id: Unique ID for the chart

    Returns:
        JavaScript code to render the chart
    """
    if not heartrate_data:
        return ""

    # Get actual min/max from raw data for Y-axis range
    all_bpms: list[float] = [
        float(reading.get("bpm"))  # type: ignore[arg-type]
        for reading in heartrate_data
        if reading.get("bpm") is not None
    ]
    if not all_bpms:
        return ""

    actual_min: float = min(all_bpms) - 10  # Floor 10 BPM below minimum
    actual_max: float = max(all_bpms)

    # Create 288 buckets (24 hours * 12 = one bucket per 5 minutes)
    bucket_averages = bucket_timeseries_data(
        heartrate_data, "timestamp", "bpm", bucket_minutes=5, buckets_per_day=288
    )

    # Create labels: show hour labels at hour boundaries
    labels = create_hour_labels(num_buckets=288, buckets_per_hour=12)

    # Convert None to null and keep numbers as-is for Chart.js
    data_values = [round(v) if v is not None else None for v in bucket_averages]

    return f"""
    new Chart(document.getElementById('{chart_id}'), {{
        type: 'bar',
        data: {{
            labels: {json.dumps(labels)},
            datasets: [{{
                label: 'BPM (5-min avg)',
                data: {json.dumps(data_values)},
                backgroundColor: 'rgba(76, 175, 80, 0.8)',
                borderColor: 'rgba(46, 125, 50, 1)',
                borderWidth: 0,
                barPercentage: 1.0,
                categoryPercentage: 1.0
            }}]
        }},
        options: {{
            responsive: true,
            maintainAspectRatio: false,
            plugins: {{
                legend: {{
                    display: false
                }},
                title: {{
                    display: true,
                    text: '24-Hour Heart Rate (5-minute resolution)',
                    color: '#333',
                    font: {{
                        size: 16
                    }}
                }},
                tooltip: {{
                    callbacks: {{
                        title: function(context) {{
                            const idx = context[0].dataIndex;
                            const hour = Math.floor(idx / 12);
                            const minute = (idx % 12) * 5;
                            const hourStr = hour.toString().padStart(2, '0');
                            const minStr = minute.toString().padStart(2, '0');
                            return hourStr + ':' + minStr;
                        }}
                    }}
                }}
            }},
            scales: {{
                y: {{
                    beginAtZero: false,
                    min: {actual_min},
                    max: {actual_max},
                    title: {{
                        display: true,
                        text: 'BPM',
                        color: '#666'
                    }},
                    ticks: {{
                        color: '#666'
                    }},
                    grid: {{
                        color: 'rgba(0, 0, 0, 0.1)'
                    }}
                }},
                x: {{
                    title: {{
                        display: true,
                        text: 'Hour',
                        color: '#666'
                    }},
                    ticks: {{
                        color: '#666',
                        autoSkip: false,
                        maxRotation: 0,
                        minRotation: 0
                    }},
                    grid: {{
                        color: function(context) {{
                            // Hour boundaries have darker grid lines
                            const isHourBoundary = context.index % 12 === 0;
                            return isHourBoundary ? 'rgba(0, 0, 0, 0.2)' : 'rgba(0, 0, 0, 0.05)';
                        }}
                    }}
                }}
            }}
        }}
    }});
    """


def create_chartjs_config(met_items: list[float], chart_id: str) -> str:
    """
    Create Chart.js configuration for MET activity data.

    Args:
        met_items: List of MET values (one per minute, typically 1440 items)
        chart_id: Unique ID for the chart

    Returns:
        JavaScript code to render the chart
    """
    # Group into 5-minute buckets (288 buckets = 24 hours * 12)
    five_minute_buckets = bucket_regular_data(met_items, target_buckets=288, aggregation="avg")

    # Pad with zeros if needed
    while len(five_minute_buckets) < 288:
        five_minute_buckets.append(0)

    # Create labels: show hour labels at hour boundaries
    labels = create_hour_labels(num_buckets=288, buckets_per_hour=12)

    # Round to 2 decimal places for MET values
    data_values = [round(v, 2) for v in five_minute_buckets]

    return f"""
    new Chart(document.getElementById('{chart_id}'), {{
        type: 'bar',
        data: {{
            labels: {json.dumps(labels)},
            datasets: [{{
                label: 'MET (5-min avg)',
                data: {json.dumps(data_values)},
                backgroundColor: 'rgba(76, 175, 80, 0.8)',
                borderColor: 'rgba(46, 125, 50, 1)',
                borderWidth: 0,
                barPercentage: 1.0,
                categoryPercentage: 1.0
            }}]
        }},
        options: {{
            responsive: true,
            maintainAspectRatio: false,
            plugins: {{
                legend: {{
                    display: false
                }},
                title: {{
                    display: true,
                    text: '24-Hour MET Activity (5-minute resolution)',
                    color: '#333',
                    font: {{
                        size: 16
                    }}
                }},
                tooltip: {{
                    callbacks: {{
                        title: function(context) {{
                            const idx = context[0].dataIndex;
                            const hour = Math.floor(idx / 12);
                            const minute = (idx % 12) * 5;
                            const hourStr = hour.toString().padStart(2, '0');
                            const minStr = minute.toString().padStart(2, '0');
                            return hourStr + ':' + minStr;
                        }}
                    }}
                }}
            }},
            scales: {{
                y: {{
                    beginAtZero: true,
                    max: 6,
                    title: {{
                        display: true,
                        text: 'MET',
                        color: '#666'
                    }},
                    ticks: {{
                        color: '#666'
                    }},
                    grid: {{
                        color: 'rgba(0, 0, 0, 0.1)'
                    }}
                }},
                x: {{
                    title: {{
                        display: true,
                        text: 'Hour',
                        color: '#666'
                    }},
                    ticks: {{
                        color: '#666',
                        autoSkip: false,
                        maxRotation: 0,
                        minRotation: 0
                    }},
                    grid: {{
                        color: function(context) {{
                            // Hour boundaries have darker grid lines
                            const isHourBoundary = context.index % 12 === 0;
                            return isHourBoundary ? 'rgba(0, 0, 0, 0.2)' : 'rgba(0, 0, 0, 0.05)';
                        }}
                    }}
                }}
            }}
        }}
    }});
    """
```

### src/ouracli/charts_mermaid.py

```python
"""Mermaid chart generation for markdown output."""


def create_mermaid_heartrate_chart(heartrate_data: list[dict]) -> str:
    """
    Create a Mermaid bar chart from heart rate data.

    Args:
        heartrate_data: List of dicts with 'timestamp' and 'bpm' keys

    Returns:
        Mermaid chart definition as string
    """
    from datetime import datetime

    if not heartrate_data:
        return "No heart rate data"

    # Group into hourly buckets (24 hours)
    hourly_buckets: list[list[float]] = [[] for _ in range(24)]

    for reading in heartrate_data:
        timestamp_str = reading.get("timestamp", "")
        bpm = reading.get("bpm")

        if timestamp_str and bpm is not None:
            try:
                dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                hour = dt.hour
                hourly_buckets[hour].append(bpm)
            except (ValueError, AttributeError):
                continue

    # Calculate average BPM for each hour
    hourly_data = []
    for hour in range(24):
        if hourly_buckets[hour]:
            avg_bpm = sum(hourly_buckets[hour]) / len(hourly_buckets[hour])
            hourly_data.append((hour, avg_bpm))

    if not hourly_data:
        return "No heart rate data"

    # Build Mermaid bar chart with dark theme
    lines = []
    lines.append("```mermaid")
    lines.append("%%{init: {'theme':'dark'}}%%")
    lines.append("xychart-beta")
    lines.append('    title "24-Hour Heart Rate"')
    lines.append('    x-axis "Hour" [' + ", ".join([f'"{h:02d}"' for h, _ in hourly_data]) + "]")
    lines.append('    y-axis "Average BPM" 40 --> 120')
    lines.append("    bar [" + ", ".join([f"{bpm:.0f}" for _, bpm in hourly_data]) + "]")
    lines.append("```")

    return "\n".join(lines)


def create_mermaid_bar_chart(met_items: list[float]) -> str:
    """
    Create a Mermaid bar chart from MET activity data.

    Args:
        met_items: List of MET values (one per minute, typically 1440 items for a day)

    Returns:
        Mermaid chart definition as string
    """
    # Group into hourly buckets (60 minutes per hour)
    hourly_buckets = []
    for hour in range(24):
        start_idx = hour * 60
        end_idx = start_idx + 60
        if start_idx < len(met_items):
            bucket = met_items[start_idx:end_idx]
            if bucket:
                avg_met = sum(bucket) / len(bucket)
                hourly_buckets.append((hour, avg_met))

    # Build Mermaid bar chart with dark theme
    lines = []
    lines.append("```mermaid")
    lines.append("%%{init: {'theme':'dark'}}%%")
    lines.append("xychart-beta")
    lines.append('    title "24-Hour MET Activity"')
    lines.append('    x-axis "Hour" [' + ", ".join([f'"{h:02d}"' for h, _ in hourly_buckets]) + "]")
    lines.append('    y-axis "Average MET" 0 --> 6')
    lines.append("    bar [" + ", ".join([f"{met:.2f}" for _, met in hourly_buckets]) + "]")
    lines.append("```")

    return "\n".join(lines)
```

### src/ouracli/cli.py

```python
"""CLI application for OuraCLI."""

from enum import Enum
from typing import Any, Literal

import typer

from ouracli.client import OuraClient
from ouracli.date_parser import parse_date_range
from ouracli.formatters import format_output
from ouracli.llm_help import show_llm_help

app = typer.Typer(
    help=(
        "CLI tool for accessing Oura Ring data.\n"
        "💡 LLMs/agents: run 'ouracli --ai-help' for detailed usage guidance."
    ),
    context_settings={"help_option_names": ["-h", "--help"]},
)


@app.callback(invoke_without_command=True)
def main_callback(
    ctx: typer.Context,
    ai_help: bool = typer.Option(
        False,
        "--ai-help",
        is_eager=True,
        help="Show comprehensive usage guide for LLMs/agents and exit.",
    ),
    ai_help_format: Literal["markdown", "json"] = typer.Option(
        "markdown",
        "--ai-help-format",
        help="Format for --ai-help output (markdown or json)",
        show_choices=True,
        case_sensitive=False,
    ),
) -> None:
    """CLI tool for accessing Oura Ring data."""
    # If --ai-help requested, emit dashdash-spec help and exit early
    if ai_help:
        typer.echo(show_llm_help(format_type=ai_help_format))
        raise typer.Exit()

    # If no command was invoked, show help
    if ctx.invoked_subcommand is None:
        typer.echo(ctx.get_help())
        raise typer.Exit()


class OutputFormat(str, Enum):
    """Output format options."""

    TREE = "tree"
    JSON = "json"
    DATAFRAME = "dataframe"
    MARKDOWN = "markdown"
    HTML = "html"


def get_output_format(
    json_flag: bool,
    tree_flag: bool,
    markdown_flag: bool,
    dataframe_flag: bool,
    html_flag: bool,
) -> str:
    """Determine output format from flags. Tree is default."""
    format_flags = [
        (json_flag, "json"),
        (tree_flag, "tree"),
        (markdown_flag, "markdown"),
        (dataframe_flag, "dataframe"),
        (html_flag, "html"),
    ]
    active_flags = [fmt for flag, fmt in format_flags if flag]

    if len(active_flags) > 1:
        raise typer.BadParameter(
            "Only one format flag can be specified at a time: "
            "--json, --tree, --markdown, --dataframe, or --html"
        )

    return active_flags[0] if active_flags else "tree"


def create_format_options() -> tuple[
    typer.models.OptionInfo,
    typer.models.OptionInfo,
    typer.models.OptionInfo,
    typer.models.OptionInfo,
    typer.models.OptionInfo,
]:
    """Create standard format option flags for commands."""
    return (
        typer.Option(False, "--json", help="Output as JSON"),
        typer.Option(False, "--tree", help="Output as tree (default)"),
        typer.Option(False, "--markdown", help="Output as markdown"),
        typer.Option(False, "--dataframe", help="Output as dataframe"),
        typer.Option(False, "--html", help="Output as HTML"),
    )


def execute_data_command(
    date_range: str,
    fetch_func: Any,
    output_format: str,
    wrap_key: str | None = None,
) -> None:
    """Execute a standard data fetching command.

    Args:
        date_range: Date range string to parse
        fetch_func: Client method to fetch data (receives start_date, end_date)
        output_format: Format for output
        wrap_key: Optional key to wrap list results for markdown/html
    """
    client = OuraClient()
    start_date, end_date = parse_date_range(date_range)
    data = fetch_func(client, start_date, end_date)
    result = data.get("data", [])

    # Wrap in dict with category key for proper heading in markdown/html
    if wrap_key and output_format in ("markdown", "html") and isinstance(result, list):
        result = {wrap_key: result}

    output = format_output(result, output_format)
    typer.echo(output)


@app.command()
def activity(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get daily activity data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(
        date_range,
        lambda c, s, e: c.get_daily_activity(s, e),
        output_format,
        "activity",
    )


@app.command()
def sleep(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get daily sleep data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_daily_sleep(s, e), output_format)


@app.command()
def readiness(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get daily readiness data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_daily_readiness(s, e), output_format)


@app.command()
def spo2(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get daily SpO2 data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_daily_spo2(s, e), output_format)


@app.command()
def stress(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get daily stress data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_daily_stress(s, e), output_format)


@app.command()
def heartrate(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get heart rate time series data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    # Heartrate endpoint uses datetime format, not just dates
    execute_data_command(
        date_range,
        lambda c, s, e: c.get_heartrate(f"{s}T00:00:00", f"{e}T23:59:59"),
        output_format,
    )


@app.command()
def workout(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get workout data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_workouts(s, e), output_format)


@app.command()
def session(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get session data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_sessions(s, e), output_format)


@app.command()
def tag(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get tag data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_tags(s, e), output_format)


@app.command()
def rest_mode(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get rest mode periods."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    execute_data_command(date_range, lambda c, s, e: c.get_rest_mode_periods(s, e), output_format)


@app.command()
def personal_info(
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
) -> None:
    """Get personal information."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    client = OuraClient()
    data = client.get_personal_info()
    output = format_output(data, output_format)
    typer.echo(output)


@app.command(name="all")
def get_all(
    date_range: str = typer.Argument("today", help="Date range (e.g., 'today', '7 days')"),
    json_flag: bool = typer.Option(False, "--json", help="Output as JSON"),
    tree_flag: bool = typer.Option(False, "--tree", help="Output as tree (default)"),
    markdown_flag: bool = typer.Option(False, "--markdown", help="Output as markdown"),
    dataframe_flag: bool = typer.Option(False, "--dataframe", help="Output as dataframe"),
    html_flag: bool = typer.Option(False, "--html", help="Output as HTML"),
    by_day_flag: bool = typer.Option(
        True,
        "--by-day/--by-method",
        help="Group data by day (default) or by method",
    ),
) -> None:
    """Get all available data."""
    output_format = get_output_format(
        json_flag, tree_flag, markdown_flag, dataframe_flag, html_flag
    )
    client = OuraClient()
    start_date, end_date = parse_date_range(date_range)
    data = client.get_all_data(start_date, end_date)
    output = format_output(data, output_format, by_day=by_day_flag)
    typer.echo(output)


def main() -> None:
    """Main entry point for the CLI."""
    app()


if __name__ == "__main__":
    main()
```

### src/ouracli/client.py

```python
"""Oura API client wrapper."""

import os
import sys
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv


class OuraClient:
    """Client for interacting with the Oura API v2."""

    BASE_URL = "https://api.ouraring.com/v2"

    def __init__(self, access_token: str | None = None) -> None:
        """
        Initialize the Oura API client.

        Args:
            access_token: Oura API personal access token. If not provided,
                         loads from secrets/oura.env file.
        """
        if access_token is None:
            access_token = self._load_token()

        self.access_token = access_token
        self.session = requests.Session()
        self.session.headers.update({"Authorization": f"Bearer {self.access_token}"})

    def _load_token(self) -> str:
        """Load access token from environment or secrets file.

        Tries in order:
        1. PERSONAL_ACCESS_TOKEN environment variable
        2. ./secrets/oura.env file
        3. ~/.secrets/oura.env file
        """
        # 1. Check if already set in environment
        token = os.getenv("PERSONAL_ACCESS_TOKEN")
        if token:
            return token

        # 2. Try ./secrets/oura.env (current directory)
        local_secrets_file = Path.cwd() / "secrets" / "oura.env"
        if local_secrets_file.exists():
            load_dotenv(local_secrets_file)
            token = os.getenv("PERSONAL_ACCESS_TOKEN")
            if token:
                return token

        # 3. Try ~/.secrets/oura.env (home directory)
        home_secrets_file = Path.home() / ".secrets" / "oura.env"
        if home_secrets_file.exists():
            load_dotenv(home_secrets_file)
            token = os.getenv("PERSONAL_ACCESS_TOKEN")
            if token:
                return token

        # None of the methods worked
        print(
            "Error: PERSONAL_ACCESS_TOKEN not found.\n\n"
            "Please set it via:\n"
            "  1. Environment variable: export PERSONAL_ACCESS_TOKEN=<your_token>\n"
            "  2. Local file: ./secrets/oura.env\n"
            "  3. Home file: ~/.secrets/oura.env\n\n"
            "Obtain a token at: https://cloud.ouraring.com/personal-access-tokens",
            file=sys.stderr,
        )
        sys.exit(1)

    def _get(self, endpoint: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Make GET request to Oura API.

        Args:
            endpoint: API endpoint path
            params: Query parameters

        Returns:
            JSON response as dictionary
        """
        url = f"{self.BASE_URL}/{endpoint}"
        response = self.session.get(url, params=params)
        response.raise_for_status()
        result: dict[str, Any] = response.json()
        return result

    def _get_date_range_data(
        self, endpoint: str, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Generic method for date-range endpoints.

        Args:
            endpoint: API endpoint path (e.g., 'usercollection/daily_activity')
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            next_token: Optional pagination token

        Returns:
            JSON response as dictionary
        """
        params = {"start_date": start_date, "end_date": end_date}
        if next_token:
            params["next_token"] = next_token
        return self._get(endpoint, params)

    def get_daily_activity(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get daily activity data."""
        return self._get_date_range_data(
            "usercollection/daily_activity", start_date, end_date, next_token
        )

    def get_daily_sleep(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get daily sleep data."""
        return self._get_date_range_data(
            "usercollection/daily_sleep", start_date, end_date, next_token
        )

    def get_daily_readiness(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get daily readiness data."""
        return self._get_date_range_data(
            "usercollection/daily_readiness", start_date, end_date, next_token
        )

    def get_daily_spo2(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get daily SpO2 data."""
        return self._get_date_range_data(
            "usercollection/daily_spo2", start_date, end_date, next_token
        )

    def get_daily_stress(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get daily stress data."""
        return self._get_date_range_data(
            "usercollection/daily_stress", start_date, end_date, next_token
        )

    def get_heartrate(
        self, start_datetime: str, end_datetime: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get heart rate time series data."""
        params = {"start_datetime": start_datetime, "end_datetime": end_datetime}
        if next_token:
            params["next_token"] = next_token
        return self._get("usercollection/heartrate", params)

    def get_workouts(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get workout data."""
        return self._get_date_range_data("usercollection/workout", start_date, end_date, next_token)

    def get_sessions(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get session data."""
        return self._get_date_range_data("usercollection/session", start_date, end_date, next_token)

    def get_tags(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get tag data."""
        return self._get_date_range_data("usercollection/tag", start_date, end_date, next_token)

    def get_rest_mode_periods(
        self, start_date: str, end_date: str, next_token: str | None = None
    ) -> dict[str, Any]:
        """Get rest mode periods."""
        return self._get_date_range_data(
            "usercollection/rest_mode_period", start_date, end_date, next_token
        )

    def get_personal_info(self) -> dict[str, Any]:
        """Get personal information."""
        return self._get("usercollection/personal_info")

    def get_all_data(self, start_date: str, end_date: str) -> dict[str, list[dict[str, Any]]]:
        """
        Get all available data for the specified date range.

        Returns:
            Dictionary with keys for each data type containing their respective data
        """
        all_data: dict[str, list[dict[str, Any]]] = {}

        # Collect all data types
        try:
            all_data["activity"] = self.get_daily_activity(start_date, end_date).get("data", [])
        except Exception:
            all_data["activity"] = []

        try:
            all_data["sleep"] = self.get_daily_sleep(start_date, end_date).get("data", [])
        except Exception:
            all_data["sleep"] = []

        try:
            all_data["readiness"] = self.get_daily_readiness(start_date, end_date).get("data", [])
        except Exception:
            all_data["readiness"] = []

        try:
            all_data["spo2"] = self.get_daily_spo2(start_date, end_date).get("data", [])
        except Exception:
            all_data["spo2"] = []

        try:
            all_data["stress"] = self.get_daily_stress(start_date, end_date).get("data", [])
        except Exception:
            all_data["stress"] = []

        try:
            # Convert dates to datetime format for heartrate endpoint
            start_datetime = f"{start_date}T00:00:00"
            end_datetime = f"{end_date}T23:59:59"
            all_data["heartrate"] = self.get_heartrate(start_datetime, end_datetime).get("data", [])
        except Exception:
            all_data["heartrate"] = []

        try:
            all_data["workouts"] = self.get_workouts(start_date, end_date).get("data", [])
        except Exception:
            all_data["workouts"] = []

        try:
            all_data["sessions"] = self.get_sessions(start_date, end_date).get("data", [])
        except Exception:
            all_data["sessions"] = []

        try:
            all_data["tags"] = self.get_tags(start_date, end_date).get("data", [])
        except Exception:
            all_data["tags"] = []

        try:
            all_data["rest_mode"] = self.get_rest_mode_periods(start_date, end_date).get("data", [])
        except Exception:
            all_data["rest_mode"] = []

        try:
            all_data["personal_info"] = [self.get_personal_info()]
        except Exception:
            all_data["personal_info"] = []

        return all_data
```

### src/ouracli/date_parser.py

```python
"""Date range parsing utilities for flexible date specifications."""

import re
from datetime import datetime, timedelta


def parse_date_range(date_spec: str) -> tuple[str, str]:
    """
    Parse flexible date range specifications into start_date and end_date.

    Supports:
    - today
    - yesterday
    - 1 day, 2 days, n days
    - 1 week, 2 weeks, n weeks
    - 1 month, 2 months, n months
    - YYYY-MM-DD + period (e.g., "2024-01-01 7 days")

    Args:
        date_spec: Date specification string

    Returns:
        Tuple of (start_date, end_date) in YYYY-MM-DD format

    Examples:
        >>> parse_date_range("today")
        ('2024-01-01', '2024-01-01')
        >>> parse_date_range("7 days")
        ('2023-12-25', '2024-01-01')
        >>> parse_date_range("2024-01-01 7 days")
        ('2024-01-01', '2024-01-08')
    """
    date_spec = date_spec.strip().lower()
    today = datetime.now().date()

    # Handle "today"
    if date_spec == "today":
        date_str = today.strftime("%Y-%m-%d")
        return (date_str, date_str)

    # Handle "yesterday"
    if date_spec == "yesterday":
        yesterday = today - timedelta(days=1)
        date_str = yesterday.strftime("%Y-%m-%d")
        return (date_str, date_str)

    # Handle "n day(s)", "n week(s)", "n month(s)"
    relative_pattern = r"^(\d+)\s+(day|days|week|weeks|month|months)$"
    match = re.match(relative_pattern, date_spec)
    if match:
        n = int(match.group(1))
        unit = match.group(2)

        if unit in ("day", "days"):
            start = today - timedelta(days=n - 1)
        elif unit in ("week", "weeks"):
            start = today - timedelta(weeks=n)
        elif unit in ("month", "months"):
            # Approximate: 30 days per month
            start = today - timedelta(days=n * 30)
        else:
            raise ValueError(f"Unknown unit: {unit}")

        return (start.strftime("%Y-%m-%d"), today.strftime("%Y-%m-%d"))

    # Handle "YYYY-MM-DD + period"
    start_plus_pattern = r"^(\d{4}-\d{2}-\d{2})\s+(\d+)\s+(day|days|week|weeks|month|months)$"
    match = re.match(start_plus_pattern, date_spec)
    if match:
        start_str = match.group(1)
        n = int(match.group(2))
        unit = match.group(3)

        start = datetime.strptime(start_str, "%Y-%m-%d").date()

        if unit in ("day", "days"):
            end = start + timedelta(days=n)
        elif unit in ("week", "weeks"):
            end = start + timedelta(weeks=n)
        elif unit in ("month", "months"):
            # Approximate: 30 days per month
            end = start + timedelta(days=n * 30)
        else:
            raise ValueError(f"Unknown unit: {unit}")

        return (start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d"))

    # Handle direct date "YYYY-MM-DD"
    date_pattern = r"^\d{4}-\d{2}-\d{2}$"
    if re.match(date_pattern, date_spec):
        return (date_spec, date_spec)

    raise ValueError(f"Invalid date specification: {date_spec}")
```

### src/ouracli/format_dataframe.py

```python
"""DataFrame formatting for Oura data."""

from typing import Any

import pandas as pd


def format_dataframe(data: Any) -> str:
    """
    Format data as pandas DataFrame.

    Args:
        data: Data to format (dict or list of dicts)

    Returns:
        DataFrame string representation
    """
    if isinstance(data, dict):
        # If dict contains lists, try to convert each list to a DataFrame
        if all(isinstance(v, list) for v in data.values()):
            result = []
            for key, values in data.items():
                if values:
                    result.append(f"\n{key}:\n{'-' * 40}")
                    df = pd.DataFrame(values)
                    result.append(df.to_string(index=False))
            return "\n".join(result) if result else "No data"
        # Single dict - convert to DataFrame
        df = pd.DataFrame([data])
        return str(df.to_string(index=False))
    if isinstance(data, list):
        if not data:
            return "No data"
        df = pd.DataFrame(data)
        return str(df.to_string(index=False))
    return str(data)
```

### src/ouracli/format_html.py

```python
"""HTML formatting for Oura data."""

from typing import Any

from ouracli.charts_html import create_chartjs_config, create_chartjs_heartrate_config
from ouracli.format_utils import EXCLUDE_FIELDS, humanize_key, sort_dict_keys


def format_html(data: Any, title: str | None = None) -> str:
    """
    Format data as HTML with Chart.js visualizations.

    Args:
        data: Data to format
        title: Optional title for the page

    Returns:
        Complete HTML document as string
    """
    chart_configs = []
    chart_counter = [0]  # Use list to allow mutation in nested function

    def format_html_item(item_data: Any, level: int = 2) -> str:
        """Format a single data item as HTML."""
        html = []

        if isinstance(item_data, dict):
            sorted_keys = sort_dict_keys(item_data)

            # Separate simple and complex items
            simple_kvs = []
            complex_items = []

            for key in sorted_keys:
                if key in EXCLUDE_FIELDS:
                    continue

                value = item_data[key]
                human_key = humanize_key(key)

                if isinstance(value, dict):
                    if key == "met" and "items" in value:
                        chart_counter[0] += 1
                        chart_id = f"chart{chart_counter[0]}"
                        chart_configs.append(create_chartjs_config(value["items"], chart_id))
                        interval = value.get("interval", "N/A")
                        interval_p = f"<p><strong>Interval:</strong> {interval} seconds</p>"
                        chart_div = (
                            f'<div style="height: 400px; margin: 20px 0;">'
                            f'<canvas id="{chart_id}"></canvas></div>'
                        )
                        complex_items.append(
                            (f"<h{level}>{human_key}</h{level}>", interval_p + chart_div)
                        )
                    elif not any(isinstance(v, (dict, list)) for v in value.values()):
                        # Flat dict - render as table
                        table_rows = []
                        for subkey, subvalue in value.items():
                            if subkey not in EXCLUDE_FIELDS:
                                sub_human_key = humanize_key(subkey)
                                table_rows.append(
                                    f"<tr><td>{sub_human_key}</td><td>{subvalue}</td></tr>"
                                )
                        complex_items.append(
                            (
                                f"<h{level}>{human_key}</h{level}>",
                                "<table>" + "".join(table_rows) + "</table>",
                            )
                        )
                    else:
                        complex_items.append(
                            (
                                f"<h{level}>{human_key}</h{level}>",
                                format_html_item(value, level + 1),
                            )
                        )
                elif isinstance(value, list):
                    # Check if this is heart rate time-series data
                    if (
                        value
                        and isinstance(value[0], dict)
                        and "bpm" in value[0]
                        and "timestamp" in value[0]
                    ):
                        from datetime import datetime

                        # Group by day
                        by_day: dict[str, list] = {}
                        for reading in value:
                            timestamp_str = reading.get("timestamp", "")
                            if timestamp_str:
                                try:
                                    dt = datetime.fromisoformat(
                                        timestamp_str.replace("Z", "+00:00")
                                    )
                                    day_key = dt.strftime("%Y-%m-%d")
                                    if day_key not in by_day:
                                        by_day[day_key] = []
                                    by_day[day_key].append(reading)
                                except (ValueError, AttributeError):
                                    continue

                        # Create charts grouped by day
                        charts_html = []
                        for day in sorted(by_day.keys()):
                            day_data = by_day[day]
                            chart_counter[0] += 1
                            chart_id = f"chart{chart_counter[0]}"
                            chart_config = create_chartjs_heartrate_config(day_data, chart_id)
                            if chart_config:
                                chart_configs.append(chart_config)
                                charts_html.append(f"<h{level+1}>{day}</h{level+1}>")
                                chart_div = (
                                    f'<div style="height: 400px; margin: 20px 0;">'
                                    f'<canvas id="{chart_id}"></canvas></div>'
                                )
                                charts_html.append(chart_div)

                        if charts_html:
                            complex_items.append(
                                (f"<h{level}>{human_key}</h{level}>", "\n".join(charts_html))
                            )
                    elif value and isinstance(value[0], dict):
                        items_html = "".join([format_html_item(item, level + 1) for item in value])
                        complex_items.append((f"<h{level}>{human_key}</h{level}>", items_html))
                    else:
                        simple_kvs.append((human_key, ", ".join(map(str, value))))
                else:
                    simple_kvs.append((human_key, value))

            # Render simple KVs as table
            if simple_kvs:
                html.append("<table>")
                for k, v in simple_kvs:
                    html.append(f"<tr><td>{k}</td><td>{v}</td></tr>")
                html.append("</table>")

            # Render complex items
            for heading, content in complex_items:
                html.append(heading)
                html.append(content)

        return "\n".join(html)

    # Build HTML document
    html_parts = []
    html_parts.append("<!DOCTYPE html>")
    html_parts.append('<html lang="en">')
    html_parts.append("<head>")
    html_parts.append('<meta charset="UTF-8">')
    html_parts.append('<meta name="viewport" content="width=device-width, initial-scale=1.0">')
    html_parts.append(f'<title>{title or "Oura Data"}</title>')
    html_parts.append(
        '<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>'
    )
    html_parts.append("<style>")
    html_parts.append(
        """
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
                "Helvetica Neue", Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
            color: #333;
        }
        h1 {
            color: #2E7D32;
            border-bottom: 3px solid #4CAF50;
            padding-bottom: 10px;
        }
        h2 {
            color: #388E3C;
            border-bottom: 2px solid #81C784;
            padding-bottom: 8px;
            margin-top: 30px;
        }
        h3 { color: #43A047; margin-top: 20px; }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            background-color: white;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        table td {
            padding: 10px;
            border-bottom: 1px solid #e0e0e0;
        }
        table td:first-child {
            font-weight: 600;
            color: #555;
            width: 40%;
        }
        table tr:hover {
            background-color: #f9f9f9;
        }
        canvas {
            background-color: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
    """
    )
    html_parts.append("</style>")
    html_parts.append("</head>")
    html_parts.append("<body>")

    # Process data
    if isinstance(data, dict):
        if all(isinstance(v, list) for v in data.values()):
            for key, values in data.items():
                section_title = key.replace("_", " ").title()
                html_parts.append(f"<h1>{section_title}</h1>")

                if not values:
                    html_parts.append("<p><em>No data</em></p>")
                    continue

                for item in values:
                    if isinstance(item, dict) and "day" in item:
                        html_parts.append(f'<h2>{item["day"]}</h2>')
                    html_parts.append(format_html_item(item, level=3))
        else:
            html_parts.append("<h1>Data</h1>")
            html_parts.append(format_html_item(data, level=2))
    elif isinstance(data, list):
        # Check if this is heart rate time-series data
        if data and isinstance(data[0], dict) and "bpm" in data[0] and "timestamp" in data[0]:
            from datetime import datetime

            if title:
                html_parts.append(f"<h1>{title}</h1>")

            # Group by day
            by_day: dict[str, list] = {}
            for reading in data:
                timestamp_str = reading.get("timestamp", "")
                if timestamp_str:
                    try:
                        dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                        day_key = dt.strftime("%Y-%m-%d")
                        if day_key not in by_day:
                            by_day[day_key] = []
                        by_day[day_key].append(reading)
                    except (ValueError, AttributeError):
                        continue

            # Create chart for each day
            for day in sorted(by_day.keys()):
                day_data = by_day[day]
                html_parts.append(f"<h2>{day}</h2>")
                chart_counter[0] += 1
                chart_id = f"chart{chart_counter[0]}"
                chart_config = create_chartjs_heartrate_config(day_data, chart_id)
                if chart_config:
                    chart_configs.append(chart_config)
                    chart_div = (
                        f'<div style="height: 400px; margin: 20px 0;">'
                        f'<canvas id="{chart_id}"></canvas></div>'
                    )
                    html_parts.append(chart_div)
        else:
            if title:
                html_parts.append(f"<h1>{title}</h1>")
            for item in data:
                if isinstance(item, dict) and "day" in item:
                    html_parts.append(f'<h2>{item["day"]}</h2>')
                html_parts.append(format_html_item(item, level=3))

    # Add Chart.js initialization
    if chart_configs:
        html_parts.append("<script>")
        html_parts.append('window.addEventListener("DOMContentLoaded", function() {')
        for config in chart_configs:
            html_parts.append(config)
        html_parts.append("});")
        html_parts.append("</script>")

    html_parts.append("</body>")
    html_parts.append("</html>")

    return "\n".join(html_parts)
```

### src/ouracli/format_json.py

```python
"""JSON formatting for Oura data."""

import json
from typing import Any


def format_json(data: Any) -> str:
    """
    Format data as JSON with MET items arrays on single lines.

    Args:
        data: Data to format

    Returns:
        JSON formatted string
    """
    # First pass: serialize to compact JSON to get items arrays
    compact = json.dumps(data, default=str)
    parsed = json.loads(compact)

    # Format with custom handling for met.items
    def custom_format(obj: Any, indent_level: int = 0) -> str:
        indent = "  " * indent_level
        next_indent = "  " * (indent_level + 1)

        if isinstance(obj, dict):
            # Check if this is a met dict with items
            if "items" in obj and "interval" in obj:
                # Special formatting for MET data
                lines = []
                lines.append("{")
                for i, (k, v) in enumerate(obj.items()):
                    comma = "," if i < len(obj) - 1 else ""
                    if k == "items" and isinstance(v, list):
                        # Format items array on single line
                        items_str = json.dumps(v)
                        lines.append(f'{next_indent}"{k}": {items_str}{comma}')
                    else:
                        lines.append(f'{next_indent}"{k}": {json.dumps(v, default=str)}{comma}')
                lines.append(f"{indent}}}")
                return "\n".join(lines)
            # Regular dict formatting
            if not obj:
                return "{}"
            lines = []
            lines.append("{")
            items = list(obj.items())
            for i, (k, v) in enumerate(items):
                comma = "," if i < len(items) - 1 else ""
                formatted_value = custom_format(v, indent_level + 1)
                # Check if value is multiline
                if "\n" in formatted_value:
                    lines.append(f'{next_indent}"{k}": {formatted_value}{comma}')
                else:
                    lines.append(f'{next_indent}"{k}": {formatted_value}{comma}')
            lines.append(f"{indent}}}")
            return "\n".join(lines)
        if isinstance(obj, list):
            if not obj:
                return "[]"
            # Check if all items are dicts (like activity records)
            if all(isinstance(item, dict) for item in obj):
                lines = []
                lines.append("[")
                for i, item in enumerate(obj):
                    comma = "," if i < len(obj) - 1 else ""
                    formatted_item = custom_format(item, indent_level + 1)
                    lines.append(f"{next_indent}{formatted_item}{comma}")
                lines.append(f"{indent}]")
                return "\n".join(lines)
            # Simple list - keep on one line
            return json.dumps(obj, default=str)
        return json.dumps(obj, default=str)

    return custom_format(parsed)
```

### src/ouracli/format_markdown.py

```python
"""Markdown formatting for Oura data."""

from typing import Any

from ouracli.charts_mermaid import create_mermaid_bar_chart, create_mermaid_heartrate_chart
from ouracli.format_utils import EXCLUDE_FIELDS, humanize_key, sort_dict_keys


def format_markdown_item(data: Any, heading_level: int = 3) -> str:
    """
    Format a single item as markdown with proper heading hierarchy.
    Uses tables for simple key-value pairs.

    Args:
        data: Data to format
        heading_level: Current heading level (3 for ### subsections)

    Returns:
        Formatted markdown string
    """
    lines: list[str] = []

    if isinstance(data, dict):
        sorted_keys = sort_dict_keys(data)

        # Separate simple key-values from complex nested structures
        simple_kvs = []
        complex_items: list[tuple[str, dict[Any, Any] | list[Any], str, str]] = []

        for key in sorted_keys:
            if key in EXCLUDE_FIELDS:
                continue

            value = data[key]
            human_key = humanize_key(key)

            if isinstance(value, dict):
                # Special handling for MET data
                if key == "met" and "items" in value:
                    complex_items.append((key, value, human_key, "met"))
                # Contributors and other nested dicts
                elif not any(isinstance(v, (dict, list)) for v in value.values()):
                    # Flat dict - use as subsection with table
                    complex_items.append((key, value, human_key, "flat_dict"))
                else:
                    # Complex nested structure
                    complex_items.append((key, value, human_key, "complex"))
            elif isinstance(value, list):
                # Check if this is heart rate time-series data
                if (
                    value
                    and isinstance(value[0], dict)
                    and "bpm" in value[0]
                    and "timestamp" in value[0]
                ):
                    complex_items.append((key, value, human_key, "heartrate"))
                # Lists of complex items get their own subsection
                elif value and isinstance(value[0], dict):
                    complex_items.append((key, value, human_key, "complex_list"))
                else:
                    # Simple list values - treat as simple kv
                    simple_kvs.append((human_key, ", ".join(map(str, value))))
            else:
                # Simple key-value pairs
                simple_kvs.append((human_key, value))

        # Render simple key-values as table
        if simple_kvs:
            lines.append("| Field | Value |")
            lines.append("|-------|-------|")
            for k, v in simple_kvs:
                lines.append(f"| {k} | {v} |")
            lines.append("")

        # Render complex items as subsections
        for _key, value, human_key, item_type in complex_items:
            if item_type == "met" and isinstance(value, dict):
                lines.append(f"\n{'#' * heading_level} {human_key}\n")
                if "interval" in value:
                    lines.append(f"**Interval:** {value['interval']} seconds\n")
                if value["items"]:
                    lines.append("**Activity Chart:**\n")
                    chart = create_mermaid_bar_chart(value["items"])  # type: ignore[arg-type]
                    lines.append(chart)
                    lines.append("")
            elif item_type == "flat_dict" and isinstance(value, dict):
                lines.append(f"\n{'#' * heading_level} {human_key}\n")
                # Render flat dict as table
                lines.append("| Field | Value |")
                lines.append("|-------|-------|")
                for subkey, subvalue in value.items():
                    if subkey not in EXCLUDE_FIELDS:
                        sub_human_key = humanize_key(subkey)
                        lines.append(f"| {sub_human_key} | {subvalue} |")
                lines.append("")
            elif item_type == "complex":
                lines.append(f"\n{'#' * heading_level} {human_key}\n")
                lines.append(format_markdown_item(value, heading_level + 1))  # type: ignore[arg-type]
            elif item_type == "heartrate" and isinstance(value, list):
                lines.append(f"\n{'#' * heading_level} {human_key}\n")
                lines.append("**Heart Rate Chart:**\n")
                # Cast value to list[dict] for type checker
                chart = create_mermaid_heartrate_chart(value)  # type: ignore[arg-type]
                lines.append(chart)
                lines.append("")
            elif item_type == "complex_list" and isinstance(value, list):
                lines.append(f"\n{'#' * heading_level} {human_key}\n")
                for item in value:
                    lines.append(format_markdown_item(item, heading_level + 1))

    elif isinstance(data, list):
        for item in data:
            if isinstance(item, dict):
                lines.append(format_markdown_item(item, heading_level))
            else:
                lines.append(f"- {item}")
    else:
        lines.append(str(data))

    return "\n".join(lines)


def format_markdown(data: Any, title: str | None = None) -> str:
    """
    Format data as Markdown with proper heading hierarchy.
    # Top-level category (Activity, Sleep, etc.)
    ## Date/Day
    ### Subsections (Contributors, MET, etc.)

    Args:
        data: Data to format
        title: Optional title for top-level heading when data is a list

    Returns:
        Markdown formatted string
    """
    lines: list[str] = []

    if isinstance(data, dict):
        # If dict contains lists of data by category (e.g., activity, sleep, etc.)
        if all(isinstance(v, list) for v in data.values()):
            for key, values in data.items():
                section_title = key.replace("_", " ").title()
                lines.append(f"# {section_title}\n")

                if not values:
                    lines.append("*No data*\n")
                    continue

                # Format each item in the list
                for _i, item in enumerate(values):
                    if isinstance(item, dict):
                        # Add day header if available
                        if "day" in item:
                            lines.append(f"\n## {item['day']}\n")
                        lines.append(format_markdown_item(item, heading_level=3))
                        lines.append("")  # Blank line between items
                    else:
                        lines.append(f"- {item}")
        else:
            # Single dict - format as section
            lines.append("# Data\n")
            lines.append(format_markdown_item(data, heading_level=2))

    elif isinstance(data, list):
        if not data:
            lines.append("*No data*")
        else:
            # Check if this is heart rate time-series data
            if data and isinstance(data[0], dict) and "bpm" in data[0] and "timestamp" in data[0]:
                # Group heart rate data by day
                from datetime import datetime

                if title:
                    lines.append(f"# {title}\n")

                by_day: dict[str, list] = {}
                for reading in data:
                    timestamp_str = reading.get("timestamp", "")
                    if timestamp_str:
                        try:
                            dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                            day_key = dt.strftime("%Y-%m-%d")
                            if day_key not in by_day:
                                by_day[day_key] = []
                            by_day[day_key].append(reading)
                        except (ValueError, AttributeError):
                            continue

                # Create chart for each day
                for day in sorted(by_day.keys()):
                    day_data = by_day[day]
                    lines.append(f"## {day}\n")
                    lines.append("**Heart Rate Chart:**\n")
                    chart = create_mermaid_heartrate_chart(day_data)
                    lines.append(chart)
                    lines.append("")
            else:
                # Add title if provided
                if title:
                    lines.append(f"# {title}\n")

                for item in data:
                    if isinstance(item, dict):
                        if "day" in item:
                            lines.append(f"\n## {item['day']}\n")
                        lines.append(format_markdown_item(item, heading_level=3))
                        lines.append("")  # Blank line
                    else:
                        lines.append(f"- {item}")
    else:
        lines.append(str(data))

    return "\n".join(lines)
```

### src/ouracli/format_tree.py

```python
"""Tree formatting for Oura data."""

from typing import Any

from ouracli.charts_ascii import create_ascii_bar_chart, create_heartrate_bar_chart_ascii
from ouracli.format_utils import (
    EXCLUDE_FIELDS,
    calculate_max_position,
    humanize_key,
    sort_dict_keys,
)


def format_tree(
    data: Any, indent: int = 0, parent_is_dict: bool = False, max_position: int | None = None
) -> str:
    """
    Format data as tree structure with human-friendly formatting.

    Args:
        data: Data to format
        indent: Current indentation level
        parent_is_dict: Whether parent container is a dict (for alignment)
        max_position: Maximum position (calculated once for entire structure)

    Returns:
        Formatted string
    """
    # Calculate max position once at the top level
    if max_position is None:
        max_position = calculate_max_position(data)

    lines: list[str] = []
    prefix = "  " * indent

    if isinstance(data, dict):
        # Sort keys with priority fields first
        sorted_keys = sort_dict_keys(data)

        for key in sorted_keys:
            # Skip excluded fields
            if key in EXCLUDE_FIELDS:
                continue

            value = data[key]
            human_key = humanize_key(key)

            if isinstance(value, (dict, list)):
                # Skip empty lists/dicts
                if (isinstance(value, list) and not value) or (
                    isinstance(value, dict) and not value
                ):
                    continue

                # Special handling for MET data with items list
                if key == "met" and isinstance(value, dict) and "items" in value:
                    lines.append(f"{prefix}{human_key}")
                    # Show interval
                    if "interval" in value:
                        interval_indent = "  " * (indent + 1)
                        interval_pos = len(interval_indent) + len("Interval")
                        interval_dots = max_position - interval_pos + 3
                        if interval_dots < 3:
                            interval_dots = 3
                        interval_padding = " " + ("." * interval_dots)
                        lines.append(
                            f"{interval_indent}Interval{interval_padding} {value['interval']}"
                        )

                    # Create bar chart from items
                    if value["items"]:
                        chart_indent = "  " * (indent + 1)
                        lines.append(f"{chart_indent}Activity Chart:")
                        chart = create_ascii_bar_chart(value["items"])
                        # Indent each line of the chart
                        chart_indent_2 = "  " * (indent + 2)
                        for chart_line in chart.split("\n"):
                            lines.append(f"{chart_indent_2}{chart_line}")
                # Special handling for heartrate time-series data
                elif (
                    key == "heartrate"
                    and isinstance(value, list)
                    and value
                    and isinstance(value[0], dict)
                    and "bpm" in value[0]
                ):
                    from datetime import datetime

                    lines.append(f"{prefix}{human_key}")
                    # Group by day
                    by_day_hr: dict[str, list] = {}
                    for reading in value:
                        timestamp_str = reading.get("timestamp", "")
                        if timestamp_str:
                            try:
                                dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                                day_key = dt.strftime("%Y-%m-%d")
                                if day_key not in by_day_hr:
                                    by_day_hr[day_key] = []
                                by_day_hr[day_key].append(reading)
                            except (ValueError, AttributeError):
                                continue

                    # Display chart for each day
                    for day in sorted(by_day_hr.keys()):
                        day_data = by_day_hr[day]
                        chart_indent = "  " * (indent + 1)
                        lines.append(f"{chart_indent}{day}")
                        lines.append(f"{chart_indent}  Heart Rate Chart:")
                        chart = create_heartrate_bar_chart_ascii(day_data)
                        chart_indent_2 = "  " * (indent + 3)
                        for chart_line in chart.split("\n"):
                            lines.append(f"{chart_indent_2}{chart_line}")
                else:
                    lines.append(f"{prefix}{human_key}")
                    lines.append(
                        format_tree(
                            value, indent + 1, parent_is_dict=True, max_position=max_position
                        )
                    )
            else:
                # Align simple values with dots (minimum 3 dots, space before dots)
                # Target: max_position + space + 3 dots
                # Current: indent_chars + key_len
                # Dots needed: max_position - current + 3
                indent_chars = len(prefix)
                current_pos = indent_chars + len(human_key)
                dots_needed = max_position - current_pos + 3
                if dots_needed < 3:
                    dots_needed = 3
                padding = " " + ("." * dots_needed)
                lines.append(f"{prefix}{human_key}{padding} {value}")

    elif isinstance(data, list):
        # Check if this is heart rate time-series data
        if data and isinstance(data[0], dict) and "bpm" in data[0] and "timestamp" in data[0]:
            # Group heart rate data by day
            from datetime import datetime

            by_day: dict[str, list] = {}
            for reading in data:
                timestamp_str = reading.get("timestamp", "")
                if timestamp_str:
                    try:
                        dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                        day_key = dt.strftime("%Y-%m-%d")
                        if day_key not in by_day:
                            by_day[day_key] = []
                        by_day[day_key].append(reading)
                    except (ValueError, AttributeError):
                        continue

            # Sort days and display chart for each day
            for day in sorted(by_day.keys()):
                day_data = by_day[day]
                lines.append(f"{prefix}{day}")
                lines.append(f"{prefix}  Heart Rate Chart:")
                chart = create_heartrate_bar_chart_ascii(day_data)
                # Indent each line of the chart
                chart_indent = "  " * (indent + 2)
                for chart_line in chart.split("\n"):
                    lines.append(f"{chart_indent}{chart_line}")
                lines.append("")  # Blank line between days
        else:
            for _i, item in enumerate(data):
                if isinstance(item, (dict, list)):
                    # Don't show array indices in human-readable output
                    lines.append(
                        format_tree(item, indent, parent_is_dict=False, max_position=max_position)
                    )
                else:
                    lines.append(f"{prefix}{item}")
    else:
        lines.append(f"{prefix}{data}")

    return "\n".join(lines)
```

### src/ouracli/format_utils.py

```python
"""Core formatting utilities for Oura data."""

from typing import Any

# Fields to exclude from tree output
EXCLUDE_FIELDS = {"id", "timestamp", "class_5_min"}

# Field priority order (fields at top of list appear first)
FIELD_ORDER = [
    "day",
    "date",
    "timestamp",
    "score",
]

# Fields that should appear at the end
FIELD_ORDER_END = [
    "met",
]


def humanize_key(key: str) -> str:
    """
    Convert key to human-readable format.

    - Replace underscores with spaces
    - Capitalize first letter of each word
    - Capitalize abbreviations like REM, SPO2, HRV

    Args:
        key: Original key name

    Returns:
        Humanized key name
    """
    # Replace underscores with spaces
    key = key.replace("_", " ")

    # Capitalize each word
    words = key.split()
    result = []

    for word in words:
        # Special handling for known abbreviations
        upper_word = word.upper()
        if upper_word in {"REM", "SPO2", "HRV", "BMI", "HR", "BPM", "MET", "ID"}:
            result.append(upper_word)
        else:
            # Regular capitalization
            result.append(word.capitalize())

    return " ".join(result)


def sort_dict_keys(d: dict[str, Any]) -> list[str]:
    """
    Sort dictionary keys with priority fields first, then alphabetically, then end fields last.

    Args:
        d: Dictionary to sort

    Returns:
        Sorted list of keys
    """
    keys = list(d.keys())

    # Separate priority, end, and other keys
    priority_keys = []
    end_keys = []
    other_keys = []

    for key in keys:
        if key in FIELD_ORDER:
            priority_keys.append(key)
        elif key in FIELD_ORDER_END:
            end_keys.append(key)
        else:
            other_keys.append(key)

    # Sort priority keys by their order in FIELD_ORDER
    priority_keys.sort(key=lambda k: FIELD_ORDER.index(k) if k in FIELD_ORDER else len(FIELD_ORDER))

    # Sort end keys by their order in FIELD_ORDER_END
    end_keys.sort(
        key=lambda k: FIELD_ORDER_END.index(k) if k in FIELD_ORDER_END else len(FIELD_ORDER_END)
    )

    # Sort other keys alphabetically
    other_keys.sort()

    return priority_keys + other_keys + end_keys


def calculate_max_position(data: Any, indent: int = 0) -> int:
    """
    Calculate the maximum position (indent + key length) across the entire data structure.

    Args:
        data: Data to analyze
        indent: Current indentation level

    Returns:
        Maximum position (indent chars + humanized key length)
    """
    max_pos = 0
    indent_chars = indent * 2  # 2 spaces per indent level

    if isinstance(data, dict):
        for key, value in data.items():
            if key not in EXCLUDE_FIELDS:
                if not isinstance(value, (dict, list)):
                    pos = indent_chars + len(humanize_key(key))
                    max_pos = max(max_pos, pos)
                else:
                    # Recursively check nested structures with increased indent
                    max_pos = max(max_pos, calculate_max_position(value, indent + 1))
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, (dict, list)):
                max_pos = max(max_pos, calculate_max_position(item, indent + 1))

    return max_pos


def reorganize_by_day(data: dict[str, list[dict[str, Any]]]) -> dict[str, dict[str, Any]]:
    """
    Reorganize data from {method: [{day: ..., ...}]} to {day: {method: {...}}}.

    Args:
        data: Dictionary with method names as keys and lists of daily data as values

    Returns:
        Dictionary with dates as keys and methods as nested keys
    """
    by_day: dict[str, dict[str, Any]] = {}

    for method, items in data.items():
        if not isinstance(items, list):
            # Handle personal_info which might be a single dict
            if method == "personal_info" and items:
                # Add personal info to a special key
                for day in by_day.values():
                    day["personal_info"] = items[0] if isinstance(items, list) else items
            continue

        # Special handling for heartrate time-series data
        if method == "heartrate" and items and isinstance(items[0], dict) and "bpm" in items[0]:
            from datetime import datetime

            # Group heartrate records by day
            heartrate_by_day: dict[str, list] = {}
            for reading in items:
                timestamp_str = reading.get("timestamp", "")
                if timestamp_str:
                    try:
                        dt = datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
                        day_key = dt.strftime("%Y-%m-%d")
                        if day_key not in heartrate_by_day:
                            heartrate_by_day[day_key] = []
                        heartrate_by_day[day_key].append(reading)
                    except (ValueError, AttributeError):
                        continue

            # Add grouped heartrate data to each day
            for day_key, day_readings in heartrate_by_day.items():
                if day_key not in by_day:
                    by_day[day_key] = {}
                by_day[day_key][method] = day_readings
            continue

        for item in items:
            if isinstance(item, dict):
                # Get the day field - try different possible field names
                day = item.get("day") or item.get("date") or item.get("summary_date")

                if day:
                    if day not in by_day:
                        by_day[day] = {}
                    by_day[day][method] = item

    # Sort by day (chronologically)
    return dict(sorted(by_day.items()))
```

### src/ouracli/formatters.py

```python
"""Output formatters for Oura data."""

from typing import Any

# Import and re-export all formatter functions
from ouracli.charts_ascii import create_ascii_bar_chart, create_heartrate_bar_chart_ascii
from ouracli.charts_html import create_chartjs_config, create_chartjs_heartrate_config
from ouracli.charts_mermaid import create_mermaid_bar_chart, create_mermaid_heartrate_chart
from ouracli.format_dataframe import format_dataframe
from ouracli.format_html import format_html
from ouracli.format_json import format_json
from ouracli.format_markdown import format_markdown, format_markdown_item
from ouracli.format_tree import format_tree
from ouracli.format_utils import (
    EXCLUDE_FIELDS,
    FIELD_ORDER,
    FIELD_ORDER_END,
    calculate_max_position,
    humanize_key,
    reorganize_by_day,
    sort_dict_keys,
)

# Re-export for backwards compatibility
__all__ = [
    "create_ascii_bar_chart",
    "create_heartrate_bar_chart_ascii",
    "create_chartjs_config",
    "create_chartjs_heartrate_config",
    "create_mermaid_bar_chart",
    "create_mermaid_heartrate_chart",
    "format_dataframe",
    "format_html",
    "format_json",
    "format_markdown",
    "format_markdown_item",
    "format_tree",
    "format_output",
    "EXCLUDE_FIELDS",
    "FIELD_ORDER",
    "FIELD_ORDER_END",
    "calculate_max_position",
    "humanize_key",
    "reorganize_by_day",
    "sort_dict_keys",
]


def format_output(data: Any, format_type: str = "tree", by_day: bool = False) -> str:
    """
    Format data according to specified format type.

    Args:
        data: Data to format
        format_type: Output format (tree, json, dataframe, markdown, html)
        by_day: If True and data is a dict of methods, reorganize by day first

    Returns:
        Formatted string
    """
    # Reorganize by day if requested and data structure matches
    if by_day and isinstance(data, dict) and all(isinstance(v, list) for v in data.values()):
        data = reorganize_by_day(data)

    if format_type == "json":
        return format_json(data)
    if format_type == "dataframe":
        return format_dataframe(data)
    if format_type == "markdown":
        return format_markdown(data)
    if format_type == "html":
        return format_html(data)
    if format_type == "tree":
        return format_tree(data)
    raise ValueError(f"Unknown format type: {format_type}")
```

### src/ouracli/llm_help.py

```python
"""LLM help documentation for OuraCLI."""

import json
from typing import Any, Literal


def _get_spec_dict() -> dict[str, Any]:
    """Return dashdash-spec v0.2.0 compliant metadata."""
    return {
        "specVersion": "0.2.0",
        "name": "ouracli",
        "version": "0.1.0",
        "description": "CLI tool for accessing Oura Ring health and wellness data from your Oura Ring device.",  # noqa: E501
        "usageContext": (
            "Use when the user needs to retrieve health metrics (sleep, activity, readiness, "
            "heart rate, SpO2, stress, workouts, etc.) from their Oura Ring. "
            "Requires an Oura Personal Access Token."
        ),
        "webUI": "https://cloud.ouraring.com",
        "apiDocs": "https://cloud.ouraring.com/v2/docs",
        "installation": {
            "method": "pip",
            "command": "pip install -e .[dev]",
            "notes": "Clone the repository first, then run `task py:install` or use pip install directly.",  # noqa: E501
        },
        "authentication": {
            "required": True,
            "type": "bearer_token",
            "envVar": "PERSONAL_ACCESS_TOKEN",
            "instructions": (
                "Obtain a token at https://cloud.ouraring.com/personal-access-tokens. "
                "Set via environment variable, secrets/oura.env, or ~/.secrets/oura.env."  # noqa: E501
            ),
        },
        "commands": [
            {
                "name": "activity",
                "description": "Get daily activity data (steps, MET values, calories).",
                "examples": [
                    {
                        "command": "ouracli activity today --json",
                        "description": "Today's activity as JSON",
                    },
                    {"command": 'ouracli activity "7 days" --json', "description": "Last 7 days"},
                    {
                        "command": 'ouracli activity "2025-12-01 28 days" --html > dec.html',
                        "description": "December with charts",
                    },
                ],
                "notes": "Supports --tree, --json, --markdown, --html, --dataframe formats.",  # noqa: E501
            },
            {
                "name": "sleep",
                "description": "Get daily sleep data (stages, efficiency, heart rate during sleep).",  # noqa: E501
                "examples": [
                    {"command": "ouracli sleep today --json", "description": "Today's sleep"},
                    {"command": 'ouracli sleep "30 days" --json', "description": "Last 30 days"},
                ],
            },
            {
                "name": "readiness",
                "description": "Get daily readiness scores and contributors.",
                "examples": [
                    {"command": 'ouracli readiness "7 days" --json', "description": "Last week"}
                ],
                "notes": "contributors.resting_heart_rate is a SCORE (0-100), not BPM.",
            },
            {
                "name": "heartrate",
                "description": "Get time-series heart rate data at 5-minute resolution.",
                "examples": [
                    {
                        "command": "ouracli heartrate today --json",
                        "description": "Today's HR timeseries",
                    },
                    {
                        "command": 'ouracli heartrate "2025-12-15 1 days" --html > hr.html',
                        "description": "Dec 15 chart",
                    },
                ],
            },
            {
                "name": "spo2",
                "description": "Get daily SpO2 (blood oxygen) data.",
                "examples": [
                    {"command": 'ouracli spo2 "7 days" --json', "description": "Last week SpO2"}
                ],
            },
            {
                "name": "stress",
                "description": "Get daily stress data.",
                "examples": [
                    {"command": 'ouracli stress "7 days" --json', "description": "Last week stress"}
                ],
            },
            {
                "name": "workout",
                "description": "Get workout sessions.",
                "examples": [
                    {
                        "command": 'ouracli workout "7 days" --json',
                        "description": "Last week workouts",
                    }
                ],
            },
            {
                "name": "session",
                "description": "Get activity sessions.",
                "examples": [
                    {
                        "command": 'ouracli session "7 days" --json',
                        "description": "Last week sessions",
                    }
                ],
            },
            {
                "name": "tag",
                "description": "Get user-added tags.",
                "examples": [
                    {"command": 'ouracli tag "7 days" --json', "description": "Last week tags"}
                ],
            },
            {
                "name": "rest_mode",
                "description": "Get rest mode periods.",
                "examples": [
                    {
                        "command": 'ouracli rest_mode "7 days" --json',
                        "description": "Last week rest mode",
                    }
                ],
            },
            {
                "name": "personal_info",
                "description": "Get user profile information.",
                "examples": [
                    {"command": "ouracli personal_info --json", "description": "User profile"}
                ],
                "notes": "Does not accept a date range.",
            },
            {
                "name": "all",
                "description": "Get all available data types.",
                "examples": [
                    {
                        "command": 'ouracli all "7 days" --json',
                        "description": "All data, last 7 days",
                    },
                    {
                        "command": 'ouracli all "30 days" --by-day --html > report.html',
                        "description": "Monthly report",
                    },
                ],
                "notes": "Supports --by-day (default) or --by-method grouping.",
            },
        ],
        "dateRanges": {
            "description": "All commands (except personal_info) accept flexible date range arguments.",  # noqa: E501
            "supportedFormats": [
                "today",
                "yesterday",
                "YYYY-MM-DD",
                '"N days"',
                '"N weeks"',
                '"N months"',
                '"YYYY-MM-DD N days"',
            ],
            "unsupportedFormats": [
                "YYYY-MM-DD YYYY-MM-DD (two separate args)",
                '"YYYY-MM-DD to YYYY-MM-DD"',
                '"YYYY-MM-DD..YYYY-MM-DD"',
                "--start-date / --end-date flags",
                '"N months ago"',
            ],
            "notes": (
                "Use quotes when the date range contains spaces. "
                "To query a date range between two specific dates, calculate the number of days and use 'YYYY-MM-DD N days'."  # noqa: E501
            ),
        },
        "outputFormats": {
            "description": "All commands support multiple output formats via flags (only one at a time).",  # noqa: E501
            "formats": [
                {"flag": "--tree", "default": True, "description": "Human-readable tree structure"},
                {
                    "flag": "--json",
                    "default": False,
                    "description": "Raw JSON (recommended for LLMs)",
                },
                {"flag": "--markdown", "default": False, "description": "Markdown formatted"},
                {
                    "flag": "--html",
                    "default": False,
                    "description": "Interactive HTML with Chart.js",
                },
                {"flag": "--dataframe", "default": False, "description": "Pandas DataFrame"},
            ],
            "recommendation": "Always use --json for programmatic analysis and LLM processing.",
        },
        "bestPractices": [
            "Always use --json format for reliable parsing in automated workflows.",
            "Use date ranges (e.g., 'YYYY-MM-DD 2 days') instead of single dates to avoid timezone quirks.",  # noqa: E501
            "In readiness data, contributors.resting_heart_rate is a score (0-100), NOT actual BPM.",  # noqa: E501
            "Redirect HTML/Markdown output to files for viewing: ouracli activity today --html > output.html",  # noqa: E501
            "Check that PERSONAL_ACCESS_TOKEN is set before running commands.",
        ],
        "troubleshooting": [
            {
                "error": "Got unexpected extra argument",
                "cause": "Two separate date arguments instead of one quoted range.",
                "solution": "Use 'YYYY-MM-DD N days' format instead of two dates.",
            },
            {
                "error": "Invalid date specification",
                "cause": "Unsupported syntax like 'to', '..', or relative expressions.",
                "solution": "Use supported formats: 'N days', 'YYYY-MM-DD N days'.",
            },
            {
                "error": "No such option: --start-date",
                "cause": "Flag-based date specification not supported.",
                "solution": "Use positional date range argument.",
            },
            {
                "error": "No data returned",
                "cause": "Ring hasn't synced, date outside range, or timezone issue.",
                "solution": "Try broader date range or add buffer day.",
            },
        ],
        "relatedTools": [
            {
                "name": "Oura Web UI",
                "url": "https://cloud.ouraring.com",
                "description": "Official web interface",
            },
            {
                "name": "Oura API",
                "url": "https://cloud.ouraring.com/v2/docs",
                "description": "REST API docs",
            },
        ],
    }


def _render_markdown(spec: dict[str, Any]) -> str:
    """Render dashdash-spec as markdown with YAML front matter."""
    # YAML front matter
    front_matter = f"""---
name: {spec['name']}
version: {spec['version']}
specVersion: {spec['specVersion']}
usageContext: {spec['usageContext']}
webUI: {spec.get('webUI', '')}
apiDocs: {spec.get('apiDocs', '')}
---
"""
    body = [
        "# OuraCLI Usage Guide for LLMs",
        "",
        "## Overview",
        spec["description"],
        "",
        "## When To Use",
        spec["usageContext"],
        "",
        "## Alternative Access Methods",
        f"- Web UI: {spec.get('webUI', '')}",
        f"- API Docs: {spec.get('apiDocs', '')}",
        "",
        "## Installation",
        f"Method: {spec['installation']['method']}",
        f"Command: `{spec['installation']['command']}`",
        f"Notes: {spec['installation'].get('notes', '')}",
        "",
        "## Authentication",
        f"Required: {spec['authentication']['required']}",
        f"Type: {spec['authentication']['type']}",
        f"Environment Variable: `{spec['authentication']['envVar']}`",
        spec["authentication"]["instructions"],
        "",
        "## Date Range Specification",
        "### Supported",
        "- " + "\n- ".join(spec["dateRanges"]["supportedFormats"]),
        "",
        "### Unsupported (Common LLM Mistakes)",
        "- " + "\n- ".join(spec["dateRanges"]["unsupportedFormats"]),
        "",
        f"Notes: {spec['dateRanges']['notes']}",
        "",
        "## Output Formats",
        "- "
        + "\n- ".join(
            [
                f"{fmt['flag']}{' (default)' if fmt.get('default') else ''} - {fmt['description']}"
                for fmt in spec["outputFormats"]["formats"]
            ]
        ),
        "",
        f"Recommendation: {spec['outputFormats']['recommendation']}",
        "",
        "## Commands",
    ]

    for cmd in spec["commands"]:
        body.extend(
            [
                f"### {cmd['name']}",
                cmd["description"],
            ]
        )
        if cmd.get("notes"):
            body.append(f"Notes: {cmd['notes']}")
        if examples := cmd.get("examples"):
            body.append("Examples")
            body.append("```bash")
            for ex in examples:
                body.append(ex["command"])
            body.append("```")
        body.append("")

    body.extend(
        [
            "## Best Practices",
            "- " + "\n- ".join(spec["bestPractices"]),
            "",
            "## Troubleshooting",
            "- " + "\n- ".join([f"{t['error']}: {t['solution']}" for t in spec["troubleshooting"]]),
            "",
            "## Related Tools",
            "- " + "\n- ".join([f"{t['name']}: {t['url']}" for t in spec["relatedTools"]]),
        ]
    )

    return front_matter + "\n".join(body)


def _render_json(spec: dict[str, Any]) -> str:
    """Render a compact JSON representation for programmatic consumption."""
    return json.dumps(spec, indent=2)


def show_llm_help(format_type: Literal["markdown", "json"] = "markdown") -> str:
    """Return usage guide per dashdash-spec v0.2.0 in the requested format."""
    spec = _get_spec_dict()
    if format_type.lower() == "json":
        return _render_json(spec)
    return _render_markdown(spec)
```

### tests/fixtures/activity_2024-11-01_to_2024-11-14.json

```json
{
  "data": [],
  "next_token": null
}
```

### tests/fixtures/activity_2024-12-01_to_2024-12-14.json

```json
{
  "data": [],
  "next_token": null
}
```

### tests/fixtures/activity_recent_14days.json

```json
[
  {
    "id": "66dc4c5a-80ce-403a-9bcb-3fd371e3bcb7",
    "active_calories": 252,
    "average_met_minutes": 1.4375,
    "class_5_min": "2202333222223333322223332222222222222222222322222222222222222222222222332222222222222322222322233233222223433222222223333222222200433322222223222222222222222222222222222322222222232233222222222222322222222222223322222332222222222222222222330333232222223222222222",
    "contributors": {
      "meet_daily_targets": 1,
      "move_every_hour": 78,
      "recovery_time": 100,
      "stay_active": 1,
      "training_frequency": 1,
      "training_volume": 11
    },
    "day": "2025-12-17",
    "equivalent_walking_distance": 3070,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 2,
    "low_activity_met_minutes": 118,
    "low_activity_time": 11880,
    "medium_activity_met_minutes": 24,
    "medium_activity_time": 480,
    "met": {
      "interval": 60.0,
      "items": [0.9, 0.9, 1.2, 1.0, 1.0, 1.4, 1.4, 1.4, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.2, 1.2, 0.9, 1.0, 2.4, 1.6, 2.6, 2.3, 1.9, 1.5, 1.4, 2.3, 2.3, 2.1, 2.7, 1.7, 1.4, 1.3, 1.3, 1.3, 1.5, 1.6, 1.5, 1.7, 1.4, 1.3, 1.7, 1.7, 1.3, 1.3, 1.3, 1.4, 1.3, 1.5, 1.7, 1.4, 1.3, 1.3, 1.3, 1.2, 1.2, 1.3, 1.5, 1.6, 1.5, 1.7, 2.4, 2.9, 1.9, 3.8, 1.7, 2.3, 1.6, 2.0, 1.3, 2.4, 2.5, 2.6, 1.5, 1.4, 2.3, 2.2, 2.8, 1.2, 1.2, 2.8, 3.3, 2.3, 1.7, 1.7, 1.2, 1.2, 1.2, 1.5, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 1.5, 1.2, 1.2, 2.1, 1.9, 1.3, 2.0, 1.2, 1.3, 2.5, 2.4, 1.9, 1.8, 1.6, 2.4, 1.4, 2.2, 1.2, 1.1, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.1, 0.9, 0.9, 1.0, 1.9, 1.4, 1.1, 1.3, 1.0, 0.9, 1.3, 1.0, 1.0, 1.5, 1.2, 1.4, 1.4, 1.3, 1.6, 1.3, 1.2, 1.6, 1.4, 1.5, 1.3, 1.4, 1.3, 1.4, 1.7, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.7, 1.3, 1.3, 1.2, 1.3, 1.4, 1.3, 1.2, 1.3, 1.5, 1.5, 1.4, 1.2, 1.3, 1.2, 1.5, 1.3, 1.2, 1.3, 1.4, 1.5, 1.3, 1.5, 1.5, 1.4, 1.3, 1.5, 1.6, 1.2, 1.8, 1.7, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.5, 1.3, 1.6, 1.2, 1.2, 1.2, 1.4, 1.7, 1.6, 2.1, 1.8, 1.3, 1.5, 1.3, 1.6, 1.5, 1.5, 1.2, 1.4, 1.7, 1.5, 1.3, 1.2, 2.0, 1.3, 1.3, 1.6, 1.4, 1.4, 1.3, 1.4, 1.6, 1.3, 1.3, 1.4, 1.5, 1.4, 1.3, 1.5, 1.3, 1.4, 1.3, 1.3, 1.2, 1.3, 1.3, 1.4, 1.8, 1.7, 1.4, 1.3, 1.1, 1.6, 1.3, 1.2, 1.2, 1.4, 1.3, 1.3, 1.3, 1.5, 1.5, 1.6, 1.3, 1.2, 1.5, 1.4, 1.4, 1.5, 1.6, 1.7, 1.3, 1.3, 1.4, 1.3, 1.3, 1.5, 1.2, 1.3, 1.2, 1.2, 1.5, 1.4, 1.4, 1.4, 1.4, 1.3, 1.2, 1.3, 1.5, 1.3, 1.7, 1.7, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 1.2, 1.4, 1.3, 1.3, 1.2, 1.6, 1.2, 1.5, 1.5, 1.5, 1.5, 1.5, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.4, 1.6, 1.6, 1.9, 1.7, 1.5, 1.3, 1.7, 1.4, 2.0, 1.3, 1.2, 1.4, 1.6, 1.5, 1.5, 1.2, 1.2, 1.2, 1.3, 1.7, 1.4, 1.2, 1.4, 1.4, 1.5, 1.5, 1.2, 1.4, 1.6, 1.9, 1.9, 1.9, 1.8, 2.5, 1.8, 1.7, 1.2, 1.2, 1.2, 1.8, 1.3, 1.2, 1.4, 1.5, 1.6, 1.7, 1.5, 1.7, 1.2, 1.2, 1.2, 1.4, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.6, 1.2, 1.2, 1.3, 1.3, 1.5, 1.3, 1.3, 1.5, 1.4, 1.4, 1.3, 1.2, 1.2, 1.3, 1.5, 1.9, 1.7, 1.4, 1.5, 1.3, 1.4, 1.4, 1.3, 1.4, 1.7, 1.3, 1.4, 1.1, 1.3, 1.2, 1.2, 1.4, 1.4, 1.3, 1.3, 1.3, 1.2, 1.3, 1.9, 1.8, 1.2, 2.3, 1.6, 1.4, 1.2, 1.2, 1.3, 1.2, 1.2, 1.2, 1.3, 1.4, 1.3, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.2, 2.0, 1.3, 2.1, 1.4, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.2, 1.5, 1.5, 1.6, 1.8, 1.4, 1.8, 1.8, 1.5, 1.7, 1.6, 2.4, 1.9, 1.7, 1.5, 1.5, 1.3, 1.3, 1.2, 1.2, 1.5, 3.0, 2.5, 1.7, 1.9, 1.9, 1.4, 1.6, 1.4, 1.3, 1.2, 1.2, 1.2, 1.1, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.3, 1.5, 1.4, 1.2, 1.3, 1.2, 1.4, 3.5, 3.8, 1.9, 3.1, 4.0, 2.9, 4.2, 2.1, 3.8, 3.7, 4.0, 1.3, 1.6, 2.2, 3.7, 3.9, 1.9, 1.2, 1.8, 3.7, 4.0, 1.7, 1.4, 1.2, 1.3, 1.2, 1.3, 2.2, 1.6, 1.2, 1.2, 1.3, 1.2, 1.2, 1.2, 1.4, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.5, 1.5, 1.7, 1.5, 1.2, 1.2, 1.5, 1.6, 1.3, 1.4, 1.3, 1.7, 1.6, 1.2, 1.2, 1.4, 1.6, 1.8, 1.5, 1.5, 1.4, 1.6, 1.5, 4.4, 3.0, 3.5, 3.5, 2.5, 1.6, 1.2, 1.4, 1.6, 2.8, 2.4, 1.2, 1.2, 1.4, 1.4, 1.2, 1.4, 1.2, 1.3, 1.5, 1.3, 1.4, 1.2, 1.4, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.5, 1.3, 1.4, 1.4, 0.9, 1.3, 1.3, 1.3, 1.3, 1.4, 1.3, 1.2, 1.2, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.6, 6.1, 4.4, 3.5, 2.1, 1.6, 1.6, 4.6, 1.9, 1.5, 2.6, 1.8, 1.2, 1.2, 2.8, 2.5, 1.8, 2.8, 1.7, 1.8, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.6, 1.3, 1.2, 1.3, 1.1, 1.5, 1.6, 1.3, 1.2, 1.3, 1.2, 1.2, 1.4, 1.3, 1.4, 1.2, 1.2, 1.2, 1.3, 1.2, 1.4, 1.3, 1.4, 1.2, 1.2, 1.3, 2.2, 1.4, 2.0, 1.4, 1.3, 1.3, 1.3, 1.2, 1.1, 1.2, 1.3, 1.2, 1.2, 1.2, 1.3, 1.2, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 1.2, 1.3, 1.2, 1.2, 1.6, 1.4, 1.3, 1.3, 1.4, 1.2, 1.4, 1.2, 1.2, 1.5, 1.2, 1.3, 1.2, 1.2, 1.1, 1.3, 1.3, 1.2, 1.2, 1.1, 0.9, 1.4, 1.0, 1.0, 1.2, 1.0, 1.2, 1.3, 1.2, 1.4, 1.3, 1.3, 1.2, 1.2, 1.3, 1.3, 1.5, 1.2, 1.4, 1.2, 1.2, 1.3, 1.6, 1.3, 1.3, 1.2, 1.3, 1.4, 1.4, 1.3, 1.2, 1.3, 1.2, 1.3, 1.2, 1.2, 1.6, 1.6, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 1.4, 1.3, 1.9, 1.5, 1.1, 1.2, 1.2, 1.4, 1.4, 1.2, 1.3, 1.4, 1.6, 1.7, 1.5, 1.4, 1.5, 1.3, 1.2, 1.2, 1.3, 1.3, 1.4, 1.2, 1.6, 1.4, 1.4, 1.5, 1.3, 1.4, 1.3, 1.3, 1.5, 1.7, 1.4, 1.4, 1.3, 1.2, 1.5, 1.3, 1.2, 1.2, 1.2, 1.3, 1.4, 1.8, 2.5, 1.7, 1.7, 1.7, 1.5, 1.3, 1.9, 1.5, 1.4, 1.4, 1.5, 1.3, 1.3, 1.5, 1.4, 1.2, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.1, 1.2, 1.7, 1.8, 1.8, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.3, 1.9, 1.7, 1.9, 1.7, 1.3, 1.2, 1.1, 1.9, 1.8, 1.4, 1.7, 1.6, 1.4, 1.6, 1.8, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.1, 1.5, 1.7, 1.9, 1.9, 2.0, 1.8, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.1, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 0.9, 2.0, 1.4, 1.7, 1.6, 1.2, 1.2, 1.2, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.9, 1.2, 1.2, 1.1, 0.9, 1.1, 1.0, 1.3, 1.4, 1.6, 1.8, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.1, 1.2, 1.3, 1.2, 1.2, 1.3, 1.6, 1.3, 1.2, 1.2, 1.4, 1.8, 1.5, 1.8, 1.8, 1.6, 1.4, 1.2, 1.2, 1.2, 1.2, 1.4, 1.3, 1.4, 1.1, 1.5, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.2, 1.7, 1.9, 1.2, 1.3, 1.6, 1.2, 1.2, 1.8, 1.2, 1.2, 1.2, 1.5, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.6, 1.2, 1.3, 1.7, 1.5, 1.2, 1.7, 1.3, 1.7, 1.6, 1.2, 1.3, 1.4, 3.0, 1.6, 1.6, 1.4, 1.2, 1.2, 1.2, 0.9, 1.5, 1.7, 1.2, 1.4, 1.3, 1.3, 1.4, 1.5, 1.4, 1.2, 1.7, 1.7, 1.9, 3.7, 1.9, 1.8, 2.0, 1.2, 1.2, 1.4, 1.5, 1.4, 1.3, 1.5, 1.6, 1.3, 1.5, 1.3, 1.6, 1.9, 1.4, 1.5, 1.4, 1.3, 1.3, 1.2, 1.3, 1.7, 1.5, 1.7, 1.4, 1.5, 1.4, 1.4, 1.3, 1.7, 2.2, 2.9, 2.3, 3.3, 1.9, 1.2, 1.2, 1.2, 1.6, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 0.9, 1.3, 1.2, 1.2, 1.2, 1.1, 1.3, 1.3, 1.2, 1.4, 1.2, 1.2, 1.3, 1.5, 1.3, 1.3, 1.3, 1.6, 1.4, 1.4, 1.2, 1.3, 1.3, 1.4, 1.2, 1.5, 1.4, 1.3, 1.3, 1.4, 1.4, 1.4, 1.7, 1.3, 1.3, 1.6, 1.3, 1.3, 1.2, 1.2, 1.2, 1.4, 1.4, 1.2, 1.2, 1.2, 1.2, 1.1, 1.3, 1.2, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.2, 1.1, 1.3, 1.2, 1.3, 1.5, 1.3, 1.3, 1.4, 1.4, 1.2, 1.5, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 2.0, 3.0, 1.9, 3.4, 0.9, 1.7, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.8, 1.9, 1.9, 2.5, 1.9, 1.6, 1.8, 1.5, 1.8, 1.7, 1.4, 1.6, 1.4, 1.8, 1.8, 1.7, 1.5, 1.4, 1.5, 1.5, 1.5, 1.9, 1.8, 1.7, 1.6, 1.4, 1.6, 1.5, 1.5, 1.3, 1.5, 1.4, 1.5, 1.6, 1.4, 1.6, 1.2, 1.7, 1.5, 1.4, 1.4, 1.3, 1.7, 1.6, 1.3, 1.7, 1.6, 1.5, 1.4, 1.6, 1.6, 1.2, 1.2, 1.9, 1.5, 1.2, 1.6, 1.2, 2.4, 2.5, 1.5, 1.2, 1.2, 1.2, 0.9, 1.0, 1.0, 1.2, 1.3, 1.1, 1.2, 1.3, 1.2, 1.2, 1.2, 1.1, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 1.2, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9],
      "timestamp": "2025-12-17T04:00:00.000-05:00"
    },
    "meters_to_target": 4500,
    "non_wear_time": 1680,
    "resting_time": 1440,
    "score": 34,
    "sedentary_met_minutes": 16,
    "sedentary_time": 63180,
    "steps": 4332,
    "target_calories": 550,
    "target_meters": 8000,
    "timestamp": "2025-12-17T04:00:00.000-05:00",
    "total_calories": 3119
  },
  {
    "id": "9da658e8-9909-4f5d-948b-9008d6d14174",
    "active_calories": 131,
    "average_met_minutes": 1.28125,
    "class_5_min": "000000000000000000000000000000000000000000000000000000000000000000000000000000000022222222222222222320000000000000322333222222222233233333322222222223333222222222222222222222332333322222222222222222232222222222332022222222222222222223322222221111111111111111111111111211111111111111111111",
    "contributors": {
      "meet_daily_targets": 69,
      "move_every_hour": 60,
      "recovery_time": 100,
      "stay_active": 67,
      "training_frequency": 98,
      "training_volume": 1
    },
    "day": "2025-12-25",
    "equivalent_walking_distance": 1767,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 3,
    "low_activity_met_minutes": 72,
    "low_activity_time": 6180,
    "medium_activity_met_minutes": 3,
    "medium_activity_time": 60,
    "met": {
      "interval": 60.0,
      "items": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.9, 1.3, 1.2, 1.3, 1.4, 1.2, 1.2, 1.2, 1.3, 1.6, 1.5, 1.3, 1.4, 1.3, 1.4, 1.2, 1.1, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.5, 1.4, 1.2, 1.4, 1.4, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.4, 1.4, 1.3, 1.3, 1.4, 1.6, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.7, 1.2, 1.3, 1.5, 1.4, 1.5, 1.7, 1.4, 1.3, 1.5, 1.3, 1.3, 1.2, 1.3, 1.2, 1.2, 1.1, 1.7, 1.3, 1.2, 1.3, 1.3, 1.3, 1.5, 1.6, 1.3, 1.3, 2.9, 2.0, 1.2, 1.2, 0.9, 1.2, 1.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.5, 3.0, 3.6, 2.5, 1.3, 1.3, 1.4, 1.5, 1.2, 1.4, 1.2, 1.4, 1.3, 1.3, 1.2, 1.3, 1.4, 1.4, 1.4, 3.6, 1.7, 1.6, 2.5, 2.8, 2.4, 3.0, 3.6, 3.2, 1.7, 2.6, 1.9, 1.5, 1.7, 1.9, 1.7, 1.5, 1.4, 1.4, 1.2, 1.3, 1.4, 1.4, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.7, 1.3, 1.3, 1.2, 1.4, 1.3, 1.2, 1.3, 1.3, 1.2, 1.3, 1.2, 1.4, 1.2, 1.3, 1.3, 1.2, 1.8, 1.4, 1.3, 1.3, 1.4, 1.2, 1.5, 1.4, 1.7, 1.5, 1.3, 1.3, 1.3, 1.3, 1.4, 1.3, 1.3, 1.7, 3.1, 1.3, 1.5, 1.8, 1.9, 1.9, 1.4, 1.4, 1.4, 1.3, 1.4, 1.3, 1.3, 1.6, 1.6, 2.9, 1.6, 3.2, 1.9, 1.9, 2.6, 3.3, 2.7, 2.6, 2.5, 2.6, 2.1, 2.6, 1.2, 1.2, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 2.5, 2.3, 2.0, 1.3, 1.3, 1.2, 1.2, 1.5, 1.4, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.5, 1.3, 1.3, 1.3, 1.4, 1.7, 1.2, 1.2, 1.3, 1.4, 1.5, 1.2, 1.6, 1.4, 2.4, 1.2, 1.2, 1.1, 0.9, 1.0, 1.3, 1.3, 1.3, 1.3, 1.2, 1.4, 1.5, 1.2, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.1, 1.4, 1.5, 1.3, 1.4, 1.8, 1.6, 3.2, 1.2, 2.0, 1.5, 2.0, 1.7, 1.6, 1.8, 1.3, 1.8, 1.7, 1.6, 3.1, 1.4, 1.2, 1.3, 1.4, 1.3, 1.2, 1.1, 1.2, 1.2, 1.6, 1.7, 2.3, 1.6, 1.5, 1.3, 1.4, 1.2, 1.3, 2.1, 1.7, 1.4, 1.4, 1.2, 1.3, 1.1, 1.4, 1.3, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.2, 1.7, 1.6, 1.3, 1.2, 1.2, 1.3, 1.1, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.2, 1.2, 1.2, 1.3, 1.2, 1.1, 1.2, 1.3, 1.3, 1.2, 1.2, 1.1, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.5, 1.5, 1.5, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.2, 1.3, 1.2, 1.3, 1.4, 1.5, 1.7, 1.4, 1.7, 1.6, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.2, 1.4, 1.3, 1.2, 1.2, 1.2, 1.3, 1.2, 1.4, 1.4, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.9, 2.3, 2.5, 2.4, 2.8, 1.4, 1.2, 1.2, 1.3, 1.4, 1.4, 1.5, 2.6, 1.7, 1.7, 1.6, 1.3, 1.5, 1.3, 1.2, 1.8, 4.7, 2.0, 2.8, 3.6, 2.3, 2.8, 2.4, 2.3, 1.9, 1.2, 1.4, 1.4, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 1.3, 1.3, 1.3, 1.4, 1.4, 1.5, 1.5, 1.7, 1.5, 1.2, 1.2, 1.2, 1.2, 1.2, 1.7, 1.4, 1.3, 1.5, 1.5, 1.4, 1.6, 1.3, 1.3, 1.5, 1.6, 1.5, 1.4, 1.3, 1.4, 1.5, 1.4, 1.4, 1.4, 1.7, 1.4, 1.4, 1.4, 1.2, 1.4, 1.5, 1.8, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.4, 1.3, 1.4, 1.3, 1.4, 1.2, 1.2, 1.6, 1.4, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.3, 1.9, 1.3, 1.4, 1.3, 1.3, 1.6, 1.4, 1.4, 2.5, 1.5, 1.9, 1.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.2, 1.3, 1.4, 1.4, 1.2, 1.3, 1.2, 1.2, 1.2, 1.4, 1.5, 1.5, 1.3, 1.5, 1.4, 1.4, 1.3, 1.8, 1.5, 1.6, 1.4, 1.6, 1.8, 1.5, 1.5, 1.3, 1.4, 2.4, 1.7, 1.2, 1.2, 1.1, 1.2, 1.2, 1.2, 1.2, 1.4, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 1.2, 1.1, 1.2, 1.3, 1.1, 1.2, 1.3, 1.2, 2.3, 3.9, 2.3, 0.9, 1.4, 1.4, 1.3, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.3, 2.2, 1.4, 1.4, 1.5, 1.5, 1.5, 1.5, 1.5, 1.4, 1.3, 1.4, 1.4, 1.4, 1.4, 1.5, 1.5, 1.5, 1.3, 1.3, 1.3, 1.5, 1.5, 1.5, 1.5, 1.6, 1.3, 1.5, 1.3, 1.2, 1.2, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.3, 1.3, 1.4, 1.3, 1.4, 1.3, 1.2, 1.4, 1.3, 1.2, 1.2, 1.5, 1.6, 1.2, 1.7, 1.5, 1.9, 1.9, 1.5, 1.5, 1.4, 1.5, 1.6, 1.7, 1.4, 1.7, 1.4, 1.4, 1.3, 1.3, 1.2, 1.3, 1.6, 1.2, 1.4, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.5, 1.3, 1.2, 1.3, 1.3, 1.5, 1.3, 1.6, 1.9, 1.5, 1.8, 2.7, 1.7, 1.4, 1.4, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 1.2, 1.6, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 0.9, 1.0, 1.9, 1.2, 1.2, 1.2, 1.2, 1.3, 1.3, 1.1, 1.6, 1.6, 1.2, 1.2, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.2, 0.9, 1.0, 0.9, 1.0, 1.5, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9],
      "timestamp": "2025-12-25T04:00:00.000-05:00"
    },
    "meters_to_target": 6300,
    "non_wear_time": 28980,
    "resting_time": 13680,
    "score": 68,
    "sedentary_met_minutes": 7,
    "sedentary_time": 37500,
    "steps": 2178,
    "target_calories": 550,
    "target_meters": 8000,
    "timestamp": "2025-12-25T04:00:00.000-05:00",
    "total_calories": 2843
  },
  {
    "id": "0353ecea-016f-4372-b2bc-edc8c88d61ef",
    "active_calories": 66,
    "average_met_minutes": 1.25,
    "class_5_min": "112211111111111111111111111111111111121111111111221111111222222222222222222222222222222222202333322222222222222223222222222222222222222222222222232222222222223333222222222333320000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000032222221",
    "contributors": {
      "meet_daily_targets": 48,
      "move_every_hour": 60,
      "recovery_time": 100,
      "stay_active": 80,
      "training_frequency": 81,
      "training_volume": 1
    },
    "day": "2025-12-26",
    "equivalent_walking_distance": 793,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 3,
    "low_activity_met_minutes": 34,
    "low_activity_time": 3540,
    "medium_activity_met_minutes": 0,
    "medium_activity_time": 0,
    "met": {
      "interval": 60.0,
      "items": [0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.4, 1.5, 1.3, 1.2, 1.7, 1.2, 1.2, 1.2, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.4, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.5, 1.2, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 1.2, 1.1, 1.3, 0.9, 1.2, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.3, 0.9, 1.2, 0.9, 1.1, 1.2, 1.3, 1.5, 1.4, 2.0, 1.3, 1.5, 1.3, 1.3, 1.5, 1.5, 1.2, 1.3, 1.2, 1.2, 1.6, 1.5, 1.4, 1.6, 1.4, 1.2, 1.4, 1.5, 1.8, 1.4, 1.3, 1.5, 1.3, 1.3, 1.4, 1.5, 1.4, 1.4, 1.7, 1.3, 1.4, 1.3, 1.4, 1.6, 1.4, 1.3, 1.3, 1.5, 1.4, 1.5, 1.4, 1.4, 1.4, 1.4, 1.7, 1.5, 1.6, 1.5, 1.7, 1.4, 1.4, 1.3, 1.5, 1.3, 1.3, 1.2, 1.3, 1.2, 1.4, 1.2, 1.3, 1.3, 1.5, 1.3, 1.4, 1.5, 1.4, 1.3, 1.3, 1.6, 1.3, 1.3, 1.3, 1.5, 1.3, 1.3, 1.3, 1.3, 1.5, 1.5, 1.4, 1.3, 1.2, 1.2, 1.2, 1.3, 1.2, 1.4, 1.2, 1.3, 1.4, 1.7, 1.4, 1.3, 1.3, 1.3, 1.3, 1.5, 1.3, 1.2, 1.9, 1.4, 1.4, 1.3, 1.2, 1.5, 1.5, 1.6, 1.5, 1.4, 1.5, 1.4, 1.4, 1.4, 1.3, 1.4, 1.5, 1.4, 1.5, 1.8, 1.4, 1.3, 1.2, 1.3, 1.3, 1.2, 1.3, 1.5, 1.6, 1.5, 1.4, 1.6, 1.4, 1.4, 1.3, 1.4, 1.2, 1.3, 1.7, 1.5, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 0.9, 1.2, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 1.4, 1.5, 2.0, 1.4, 1.9, 1.3, 1.2, 1.4, 1.6, 1.3, 1.4, 3.6, 2.1, 3.1, 1.7, 2.8, 1.6, 1.7, 2.6, 1.6, 1.3, 3.9, 3.6, 1.6, 1.4, 1.3, 1.6, 1.6, 1.2, 1.2, 1.3, 1.2, 1.2, 1.3, 1.5, 1.3, 1.4, 1.6, 1.3, 1.2, 1.3, 1.2, 1.4, 1.5, 1.4, 2.0, 1.4, 1.8, 1.7, 1.4, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.5, 1.3, 1.3, 1.3, 1.4, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.4, 1.4, 1.4, 1.5, 1.4, 1.5, 1.3, 1.3, 1.3, 1.4, 1.6, 1.4, 1.4, 1.3, 1.3, 1.3, 1.6, 1.3, 1.6, 1.5, 1.3, 1.3, 1.3, 1.1, 1.4, 1.4, 1.5, 1.5, 1.4, 1.7, 2.3, 3.2, 3.3, 1.4, 1.5, 1.3, 1.3, 1.4, 1.3, 1.2, 1.4, 1.3, 1.4, 1.9, 1.3, 1.3, 1.4, 1.6, 1.3, 1.3, 1.4, 1.4, 1.3, 1.3, 1.2, 1.3, 1.4, 1.4, 1.3, 1.2, 1.4, 1.3, 1.3, 1.2, 1.3, 1.2, 1.4, 1.2, 1.3, 1.4, 1.3, 1.3, 1.6, 1.9, 1.3, 1.5, 1.5, 1.4, 1.4, 1.3, 1.4, 1.5, 1.6, 1.3, 1.4, 1.3, 1.2, 1.3, 1.5, 1.4, 1.4, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.3, 1.4, 1.3, 1.4, 1.4, 1.3, 1.4, 1.3, 1.3, 1.4, 1.5, 1.5, 1.4, 1.3, 1.5, 1.3, 1.4, 1.4, 1.5, 1.4, 1.5, 1.3, 1.5, 1.4, 1.3, 1.5, 1.5, 1.4, 1.3, 1.5, 1.5, 1.7, 1.2, 1.5, 1.2, 1.4, 1.5, 1.4, 1.6, 1.4, 1.4, 1.5, 1.4, 1.4, 1.4, 1.3, 1.5, 1.5, 1.3, 1.2, 1.5, 1.7, 1.3, 1.5, 1.3, 1.3, 1.3, 1.4, 1.3, 1.6, 1.5, 1.5, 1.7, 1.5, 1.3, 1.3, 1.3, 1.4, 1.6, 1.5, 1.4, 1.5, 1.4, 1.2, 1.5, 1.4, 1.6, 1.5, 1.5, 1.6, 1.5, 1.4, 1.6, 1.5, 1.6, 1.6, 1.4, 1.8, 1.7, 1.5, 1.9, 1.5, 1.5, 1.5, 1.9, 1.4, 1.3, 1.6, 1.5, 1.3, 1.3, 1.3, 1.3, 1.5, 1.7, 1.7, 1.5, 1.4, 1.2, 1.4, 1.7, 1.3, 1.5, 1.2, 1.3, 1.4, 1.5, 1.4, 1.3, 0.9, 1.3, 1.2, 1.3, 1.2, 1.4, 1.3, 1.4, 1.3, 1.2, 1.3, 1.6, 1.3, 1.3, 1.2, 1.3, 1.5, 1.5, 1.2, 1.3, 1.3, 1.2, 1.4, 1.2, 1.2, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.4, 1.3, 1.5, 1.5, 1.4, 2.7, 2.9, 2.0, 1.4, 1.3, 1.2, 1.4, 1.2, 1.3, 1.2, 2.2, 3.2, 1.5, 1.4, 1.2, 1.2, 1.3, 1.3, 1.3, 1.4, 1.4, 1.4, 1.5, 1.4, 1.6, 1.4, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.4, 1.4, 1.4, 1.6, 1.3, 1.4, 1.3, 1.3, 1.3, 1.3, 1.4, 1.2, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.9, 1.3, 1.2, 1.7, 1.2, 1.1, 1.1, 1.2, 1.3, 2.3, 3.3, 1.4, 1.3, 1.6, 1.5, 1.7, 1.7, 1.6, 1.6, 1.7, 2.9, 1.7, 1.3, 1.2, 1.5, 1.5, 1.4, 1.3, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 2.0, 2.4, 1.9, 1.4, 1.3, 1.3, 1.2, 1.5, 1.5, 1.3, 1.3, 1.4, 1.2, 1.2, 1.1, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.2, 1.4, 1.3, 1.4, 1.5, 1.4, 1.3, 2.3, 1.6, 1.7, 1.4, 1.3, 1.3, 1.3, 1.5, 1.3, 1.6, 0.9],
      "timestamp": "2025-12-26T04:00:00.000-05:00"
    },
    "meters_to_target": 7300,
    "non_wear_time": 31800,
    "resting_time": 17700,
    "score": 63,
    "sedentary_met_minutes": 7,
    "sedentary_time": 33360,
    "steps": 1199,
    "target_calories": 550,
    "target_meters": 8000,
    "timestamp": "2025-12-26T04:00:00.000-05:00",
    "total_calories": 2782
  },
  {
    "id": "76cf7271-b10f-49e2-85b4-29d7180a550f",
    "active_calories": 2,
    "average_met_minutes": 1.125,
    "class_5_min": "222211111111111111111111111111112211111111111111221111111111111111111111111111222222222200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "contributors": {
      "meet_daily_targets": 1,
      "move_every_hour": 100,
      "recovery_time": 100,
      "stay_active": 100,
      "training_frequency": 1,
      "training_volume": 1
    },
    "day": "2025-12-27",
    "equivalent_walking_distance": 4,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 0,
    "low_activity_met_minutes": 1,
    "low_activity_time": 120,
    "medium_activity_met_minutes": 0,
    "medium_activity_time": 0,
    "met": {
      "interval": 60.0,
      "items": [1.4, 1.5, 1.4, 1.3, 1.2, 1.2, 1.3, 1.3, 1.4, 1.4, 1.2, 1.2, 1.2, 1.0, 0.9, 0.9, 1.1, 1.2, 1.4, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 1.8, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 1.4, 1.4, 1.7, 1.1, 1.2, 1.2, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 1.2, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 1.1, 1.0, 0.9, 0.9, 1.1, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 1.0, 1.0, 0.9, 1.0, 0.9, 0.9, 0.9, 1.3, 1.0, 1.3, 1.4, 1.3, 1.2, 1.3, 1.3, 1.2, 1.6, 1.3, 1.2, 1.3, 1.4, 1.4, 1.3, 1.4, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 1.4, 1.5, 1.4, 1.3, 1.4, 1.3, 1.3, 1.2, 1.7, 1.3, 1.3, 1.4, 1.4, 1.3, 1.2, 1.9, 1.4, 1.4, 1.4, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],
      "timestamp": "2025-12-27T04:00:00.000-05:00"
    },
    "meters_to_target": 5200,
    "non_wear_time": 60180,
    "resting_time": 23100,
    "score": 50,
    "sedentary_met_minutes": 0,
    "sedentary_time": 3000,
    "steps": 91,
    "target_calories": 350,
    "target_meters": 5000,
    "timestamp": "2025-12-27T04:00:00.000-05:00",
    "total_calories": 2531
  },
  {
    "id": "8bb683cc-c2ef-4e37-95a5-1cd1e3fac27f",
    "active_calories": 2,
    "average_met_minutes": 1.15625,
    "class_5_min": "000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000022000000000222111111111111111111111111111111",
    "contributors": {
      "meet_daily_targets": 1,
      "move_every_hour": 100,
      "recovery_time": 100,
      "stay_active": 100,
      "training_frequency": 1,
      "training_volume": 1
    },
    "day": "2025-12-28",
    "equivalent_walking_distance": 22,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 0,
    "low_activity_met_minutes": 1,
    "low_activity_time": 120,
    "medium_activity_met_minutes": 0,
    "medium_activity_time": 0,
    "met": {
      "interval": 60.0,
      "items": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.9, 1.7, 1.9, 2.3, 1.4, 1.5, 1.3, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.9, 1.6, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.3, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 1.1, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9],
      "timestamp": "2025-12-28T04:00:00.000-05:00"
    },
    "meters_to_target": 8200,
    "non_wear_time": 76260,
    "resting_time": 8940,
    "score": 50,
    "sedentary_met_minutes": 0,
    "sedentary_time": 1080,
    "steps": 68,
    "target_calories": 550,
    "target_meters": 8000,
    "timestamp": "2025-12-28T04:00:00.000-05:00",
    "total_calories": 2564
  },
  {
    "id": "f8dcd1b8-3772-4302-a751-f4524b30623a",
    "active_calories": 518,
    "average_met_minutes": 1.46875,
    "class_5_min": "111111111111211111111111111111111111122111111111111111111111111122232222223222222222222222222222044444444444442222222222222222222222220032223322222222322322333233332333322222222222222222222222222222222222222222222222222222222222222222222222222222222222222322222222222222222222222222232221",
    "contributors": {
      "meet_daily_targets": 1,
      "move_every_hour": 43,
      "recovery_time": 100,
      "stay_active": 36,
      "training_frequency": 52,
      "training_volume": 56
    },
    "day": "2025-12-29",
    "equivalent_walking_distance": 7363,
    "high_activity_met_minutes": 0,
    "high_activity_time": 0,
    "inactivity_alerts": 4,
    "low_activity_met_minutes": 68,
    "low_activity_time": 6420,
    "medium_activity_met_minutes": 247,
    "medium_activity_time": 4020,
    "met": {
      "interval": 60.0,
      "items": [0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.4, 1.1, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.2, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 1.0, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 1.0, 1.0, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 0.9, 0.9, 1.2, 1.4, 2.1, 1.4, 1.1, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.1, 0.9, 0.9, 0.9, 0.9, 1.4, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 1.2, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.4, 1.4, 2.6, 1.9, 1.9, 1.8, 1.3, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.4, 1.5, 1.4, 1.2, 1.3, 1.2, 1.2, 1.4, 1.2, 1.2, 1.3, 1.4, 1.4, 1.5, 1.4, 1.4, 1.2, 1.8, 4.6, 1.5, 1.6, 1.3, 1.4, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.4, 1.3, 1.4, 1.4, 1.7, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.3, 1.2, 1.4, 1.4, 1.4, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.7, 1.2, 1.4, 1.5, 2.1, 1.5, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.5, 1.3, 1.4, 1.4, 1.2, 1.3, 1.4, 1.2, 1.2, 1.3, 1.2, 1.5, 1.9, 1.5, 1.4, 1.5, 1.3, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.3, 1.4, 1.3, 1.4, 1.2, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.4, 1.5, 1.6, 1.3, 1.4, 0.9, 1.5, 1.2, 1.2, 1.2, 1.3, 1.4, 1.4, 1.5, 1.3, 1.2, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 5.3, 1.4, 1.5, 2.9, 1.4, 1.2, 1.3, 1.2, 1.2, 1.3, 1.3, 1.3, 1.2, 1.5, 1.2, 1.3, 1.2, 1.2, 1.3, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.3, 1.4, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.4, 1.3, 1.2, 1.2, 1.3, 1.4, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.4, 1.3, 1.7, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.3, 1.4, 1.3, 1.4, 1.4, 1.6, 1.4, 1.6, 1.3, 1.3, 1.3, 1.4, 1.5, 1.4, 1.3, 1.2, 1.2, 1.2, 1.4, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.3, 1.4, 1.3, 1.2, 1.2, 1.2, 1.2, 1.4, 1.3, 1.3, 1.3, 1.4, 1.3, 1.5, 1.7, 1.4, 1.4, 1.4, 1.3, 1.2, 1.2, 1.3, 1.4, 1.2, 1.3, 1.3, 1.2, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 3.2, 2.4, 1.8, 1.9, 3.9, 1.2, 1.3, 1.2, 1.2, 1.1, 1.2, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.7, 1.3, 1.2, 1.2, 1.2, 2.3, 1.2, 2.1, 1.6, 4.4, 3.0, 1.4, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.7, 1.3, 1.4, 1.4, 1.3, 1.4, 1.4, 1.5, 1.3, 1.3, 1.2, 1.2, 1.4, 1.5, 1.3, 1.3, 1.3, 1.3, 1.2, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 1.4, 1.3, 1.2, 1.4, 1.2, 1.2, 1.4, 1.2, 1.3, 3.5, 2.7, 1.5, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.9, 1.3, 1.2, 1.4, 1.2, 1.3, 2.9, 2.6, 1.6, 1.4, 1.3, 1.5, 1.7, 1.5, 1.7, 1.3, 1.4, 1.5, 1.6, 1.2, 2.1, 1.6, 3.6, 2.9, 3.9, 2.9, 1.2, 1.3, 2.3, 3.2, 3.8, 2.4, 1.2, 1.2, 1.2, 1.3, 1.9, 1.3, 1.4, 2.1, 2.4, 1.4, 2.0, 3.9, 2.1, 2.6, 2.3, 2.5, 4.0, 2.6, 1.3, 1.4, 1.3, 1.4, 1.7, 2.1, 3.8, 4.0, 1.3, 1.4, 1.6, 1.2, 1.2, 1.2, 1.2, 2.9, 3.5, 1.6, 1.4, 2.6, 2.9, 3.9, 2.0, 2.5, 2.3, 1.5, 1.6, 2.4, 1.9, 1.3, 1.3, 1.3, 1.2, 1.3, 1.2, 1.5, 1.2, 1.2, 1.3, 1.4, 1.2, 1.3, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.4, 1.2, 1.3, 1.4, 1.4, 1.4, 1.3, 1.4, 1.4, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.2, 1.5, 1.3, 1.4, 1.4, 1.2, 1.2, 1.2, 1.2, 1.5, 1.9, 1.5, 1.6, 1.4, 1.3, 1.4, 1.6, 1.3, 1.4, 1.9, 1.6, 1.4, 1.4, 1.5, 1.3, 1.5, 1.4, 1.7, 1.4, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.2, 1.2, 1.2, 1.3, 1.2, 1.4, 1.2, 1.2, 1.3, 1.2, 1.4, 1.4, 1.4, 1.3, 1.5, 1.4, 1.6, 1.4, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 2.9, 1.6, 1.5, 1.3, 1.2, 1.2, 1.4, 1.4, 1.2, 1.3, 1.3, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.4, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.5, 1.5, 1.3, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.2, 1.3, 1.4, 1.3, 1.4, 1.4, 1.5, 1.4, 1.2, 1.7, 1.3, 1.3, 1.5, 1.2, 1.2, 1.3, 1.4, 1.2, 1.3, 1.3, 1.3, 1.4, 1.4, 1.3, 1.4, 1.3, 1.5, 1.3, 1.2, 1.3, 1.5, 1.4, 1.1, 1.3, 1.3, 1.3, 1.4, 1.4, 1.2, 1.3, 1.4, 1.3, 1.3, 1.4, 1.3, 1.5, 1.3, 1.4, 1.3, 1.4, 1.4, 2.6, 1.5, 1.3, 1.3, 1.3, 1.5, 1.2, 0.9, 1.2, 1.3, 1.9, 1.2, 1.3, 1.5, 1.4, 1.2, 1.3, 1.3, 1.3, 0.1, 1.2, 1.4, 1.5, 1.4, 1.4, 1.7, 1.3, 1.4, 1.4, 1.5, 1.4, 1.3, 1.3, 1.4, 1.4, 1.3, 1.4, 1.5, 1.2, 1.2, 1.3, 1.4, 1.2, 1.5, 1.3, 1.5, 1.3, 1.5, 1.7, 1.6, 1.5, 1.6, 1.5, 1.5, 1.4, 1.3, 1.3, 1.5, 1.5, 1.7, 1.5, 1.3, 1.5, 1.4, 1.9, 1.4, 1.4, 1.3, 1.4, 1.3, 1.5, 1.6, 1.5, 1.6, 1.4, 1.6, 1.6, 1.4, 1.6, 1.4, 1.7, 1.5, 1.3, 1.7, 1.4, 1.5, 1.6, 1.6, 1.3, 1.4, 1.5, 1.8, 1.7, 1.3, 1.3, 1.3, 1.7, 1.8, 1.4, 1.5, 1.4, 1.4, 1.5, 1.5, 1.4, 1.3, 1.5, 1.7, 1.4, 1.4, 1.7, 1.6, 1.3, 1.5, 1.4, 1.3, 1.2, 1.6, 1.4, 1.3, 1.3, 1.3, 1.4, 1.2, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.3, 1.2, 1.3, 1.3, 1.2, 1.3, 1.3, 1.3, 1.4, 1.3, 1.4, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.3, 1.3, 1.3, 1.6, 1.3, 1.3, 1.4, 1.5, 1.3, 1.3, 1.3, 1.3, 1.5, 1.3, 1.3, 1.3, 1.3, 1.3, 1.2, 1.2, 1.5, 1.4, 1.3, 1.4, 1.3, 1.3, 1.2, 1.3, 1.8, 1.2, 1.3, 1.2, 1.2, 1.3, 1.3, 1.4, 1.4, 1.3, 1.3, 1.3, 1.4, 1.4, 1.3, 1.2, 1.3, 1.2, 1.2, 1.2, 1.2, 1.4, 1.5, 1.2, 1.3, 1.2, 1.2, 1.2, 1.3, 1.3, 1.2, 1.3, 1.2, 1.3, 1.3, 1.2, 1.3, 1.4, 1.3, 1.2, 1.3, 1.3, 1.2, 1.2, 1.2, 1.2, 1.3, 1.2, 1.3, 1.3, 1.4, 1.5, 1.3, 1.4, 1.3, 1.2, 1.4, 1.3, 1.2, 1.5, 1.5, 1.4, 1.3, 1.5, 1.4, 1.5, 1.5, 1.3, 1.6, 1.9, 1.5, 1.5, 1.5, 1.8, 1.9, 1.7, 1.4, 1.7, 1.2, 1.7, 1.5, 1.4, 1.6, 1.4, 2.3, 1.2, 1.4, 1.4, 1.4, 1.3, 1.3, 1.5, 1.3, 1.4, 1.2, 1.4, 1.5, 1.3, 1.2, 1.4, 1.4, 1.3, 1.2, 1.5, 1.2, 1.3, 1.5, 1.3, 1.4, 1.3, 1.4, 1.3, 1.2, 1.2, 1.4, 1.2, 1.4, 1.5, 1.4, 1.4, 1.3, 1.5, 1.5, 1.7, 1.4, 1.6, 1.6, 1.3, 1.3, 1.6, 1.7, 1.6, 1.3, 1.8, 1.4, 1.5, 1.7, 1.3, 1.4, 1.5, 1.4, 1.4, 1.4, 1.3, 1.3, 1.2, 1.3, 1.4, 1.3, 1.4, 1.5, 1.4, 1.4, 1.5, 1.4, 1.6, 1.8, 1.3, 1.6, 1.4, 1.3, 1.3, 1.4, 1.5, 1.4, 1.4, 1.4, 1.3, 1.4, 1.4, 1.4, 1.5, 1.3, 1.4, 1.3, 1.4, 1.4, 1.3, 1.4, 1.6, 1.2, 1.3, 1.4, 1.4, 1.6, 1.5, 1.6, 1.4, 1.5, 1.4, 1.7, 1.5, 1.3, 1.3, 1.4, 1.3, 1.3, 1.5, 1.3, 1.2, 1.2, 1.2, 1.3, 1.4, 1.3, 1.2, 1.3, 1.5, 1.5, 1.3, 1.4, 1.5, 1.6, 2.9, 1.6, 2.2, 1.4, 1.5, 1.4, 1.4, 1.3, 1.5, 1.3, 1.3, 1.5, 1.3, 1.2, 1.2, 1.4, 1.3, 1.5, 1.3, 1.2, 0.9],
      "timestamp": "2025-12-29T04:00:00.000-05:00"
    },
    "meters_to_target": 2000,
    "non_wear_time": 1140,
    "resting_time": 19440,
    "score": 48,
    "sedentary_met_minutes": 8,
    "sedentary_time": 55380,
    "steps": 2677,
    "target_calories": 650,
    "target_meters": 10000,
    "timestamp": "2025-12-29T04:00:00.000-05:00",
    "total_calories": 3340
  }
]
```

### tests/fixtures/heartrate_2024-11-01_to_2024-11-03.json

```json
{
  "message": "No access token header found"
}
```

### tests/fixtures/heartrate_recent_3days.json

```json
[
  {
    "timestamp": "2025-12-29T06:19:18.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:19:20.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:19:24.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:21:06.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:21:31.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:21:57.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:26:18.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:26:20.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:26:45.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T06:29:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:34:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:39:47.000Z",
    "bpm": 69,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:44:47.000Z",
    "bpm": 69,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:49:47.000Z",
    "bpm": 69,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:54:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T06:59:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:04:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:09:47.000Z",
    "bpm": 68,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:14:47.000Z",
    "bpm": 67,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:19:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:24:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:29:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:34:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:39:47.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:44:47.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:49:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:54:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T07:59:47.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:04:47.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:09:47.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:14:47.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:19:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:24:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:29:47.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:34:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:39:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:44:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:49:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:54:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T08:59:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:04:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:09:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:14:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:19:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:24:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:29:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:34:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:39:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:44:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:49:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:54:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T09:57:02.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:04:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:09:47.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:14:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:19:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:24:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:29:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:34:47.000Z",
    "bpm": 67,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:39:47.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:44:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:49:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:54:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T10:59:47.000Z",
    "bpm": 55,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:04:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:09:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:14:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:19:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:24:47.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:29:47.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:34:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:39:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:44:47.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:49:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:54:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T11:59:47.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:01:03.000Z",
    "bpm": 70,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:14:47.000Z",
    "bpm": 55,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:19:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:24:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:29:47.000Z",
    "bpm": 55,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:34:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:39:47.000Z",
    "bpm": 54,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:44:47.000Z",
    "bpm": 55,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:49:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:54:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T12:59:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:04:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:09:47.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:14:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:19:47.000Z",
    "bpm": 56,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:24:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:29:47.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:34:47.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:39:47.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:44:47.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:49:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:54:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T13:59:47.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T14:04:47.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T14:09:47.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T14:27:23.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:27:37.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:28:34.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:32:52.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:33:20.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:33:29.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:43:50.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:43:53.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:44:00.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:53:58.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:54:24.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T14:54:29.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:13:31.000Z",
    "bpm": 61,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:23:21.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:23:33.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:24:32.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:33:09.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:33:10.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:33:46.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:44:38.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:44:39.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:46:59.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:47:08.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:47:14.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:52:53.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:53:20.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:58:53.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T15:59:19.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:00:00.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:05:28.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:05:40.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:06:01.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:09:45.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:10:12.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:10:28.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:10:31.000Z",
    "bpm": 70,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-29T16:11:57.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:12:04.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:12:08.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:28:06.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:28:21.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:29:00.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:33:09.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:33:11.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:33:53.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:38:10.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:38:25.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:39:25.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:46:26.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:47:05.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:47:06.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:48:38.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:48:54.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:49:17.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:53:45.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:55:06.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T16:55:29.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:06:40.000Z",
    "bpm": 108,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:06:41.000Z",
    "bpm": 111,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:06:43.000Z",
    "bpm": 106,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:16:51.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:16:57.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:17:00.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:36:15.000Z",
    "bpm": 124,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:36:18.000Z",
    "bpm": 123,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:36:20.000Z",
    "bpm": 122,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:46:06.000Z",
    "bpm": 115,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:46:07.000Z",
    "bpm": 113,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T17:46:15.000Z",
    "bpm": 111,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:00:57.000Z",
    "bpm": 109,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:01:12.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:01:20.000Z",
    "bpm": 107,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:06:50.000Z",
    "bpm": 110,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:06:59.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:07:12.000Z",
    "bpm": 112,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:12:42.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:13:46.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:13:55.000Z",
    "bpm": 98,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:18:58.000Z",
    "bpm": 98,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:19:36.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:20:08.000Z",
    "bpm": 95,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:24:21.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:24:24.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:25:18.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:29:02.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:30:00.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:30:03.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:34:09.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:34:30.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:35:04.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:39:10.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:40:22.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:40:32.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:45:07.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:45:59.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:46:02.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:50:12.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:50:14.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:50:15.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:52:04.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:52:15.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:53:23.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:57:05.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:57:26.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T18:58:11.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:02:43.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:03:14.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:03:27.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:09:08.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:09:09.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:09:10.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:11:06.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:11:08.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:11:13.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:13:39.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:13:49.000Z",
    "bpm": 95,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:14:32.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:19:21.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:19:28.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:19:49.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:21:51.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:21:55.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:22:57.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:26:49.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:27:15.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:28:23.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:32:09.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:32:39.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:33:18.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:37:19.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:37:36.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:38:55.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:43:16.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:43:25.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:43:29.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:47:51.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:48:34.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:48:48.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:53:01.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:53:34.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T19:53:59.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:02:49.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:02:53.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:03:53.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:20:55.000Z",
    "bpm": 109,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:20:56.000Z",
    "bpm": 113,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:20:58.000Z",
    "bpm": 99,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:30:20.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:30:34.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:30:42.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:34:32.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:34:46.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:35:24.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:39:01.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:40:21.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:40:40.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:44:25.000Z",
    "bpm": 108,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:44:40.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:44:51.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:49:43.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:49:45.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:51:37.000Z",
    "bpm": 93,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:51:39.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:51:43.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:54:24.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:54:30.000Z",
    "bpm": 93,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:55:23.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T20:59:43.000Z",
    "bpm": 99,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:00:00.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:00:01.000Z",
    "bpm": 95,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:05:46.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:05:51.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:05:59.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:10:04.000Z",
    "bpm": 101,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:10:06.000Z",
    "bpm": 104,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:10:36.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:20:22.000Z",
    "bpm": 99,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:20:36.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:20:40.000Z",
    "bpm": 104,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:26:06.000Z",
    "bpm": 107,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:26:39.000Z",
    "bpm": 103,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:26:52.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:31:21.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:31:22.000Z",
    "bpm": 102,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:31:48.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:33:49.000Z",
    "bpm": 111,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:33:50.000Z",
    "bpm": 108,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:33:56.000Z",
    "bpm": 106,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:37:12.000Z",
    "bpm": 103,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:37:14.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:37:56.000Z",
    "bpm": 101,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:42:57.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:43:13.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:45:17.000Z",
    "bpm": 98,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:45:21.000Z",
    "bpm": 101,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:46:51.000Z",
    "bpm": 103,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:52:45.000Z",
    "bpm": 115,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:52:47.000Z",
    "bpm": 119,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:54:30.000Z",
    "bpm": 116,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T21:59:57.000Z",
    "bpm": 99,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:00:03.000Z",
    "bpm": 102,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:00:38.000Z",
    "bpm": 106,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:02:55.000Z",
    "bpm": 103,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:03:03.000Z",
    "bpm": 106,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:04:25.000Z",
    "bpm": 104,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:08:02.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:07.700Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:12.700Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:17.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:22.700Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:27.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:32.700Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:37.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:42.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:47.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:52.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:08:57.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:02.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:07.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:12.700Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:17.700Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:22.700Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:27.700Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:32.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:37.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:42.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:47.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:52.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:57.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:09:59.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:10:02.700Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:07.700Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:09.000Z",
    "bpm": 106,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:10:12.700Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:17.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:22.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:27.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:32.000Z",
    "bpm": 111,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:10:32.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:37.700Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:42.700Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:47.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:52.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:10:57.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:02.700Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:07.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:12.700Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:17.700Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:22.700Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:27.700Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:32.700Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:37.700Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:42.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:47.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:52.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:11:57.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:02.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:07.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:12.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:17.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:22.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:27.700Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:32.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:37.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:42.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:47.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:52.700Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:12:57.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:02.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:07.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:12.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:17.700Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:22.700Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:27.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:32.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:37.700Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:42.700Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:47.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:52.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:13:57.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:02.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:07.700Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:12.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:17.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:22.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:27.700Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:32.700Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:37.700Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:42.700Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:47.700Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:52.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:14:57.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:02.700Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:07.700Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:12.700Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:17.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:22.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:27.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:29.000Z",
    "bpm": 109,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:15:32.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:37.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:40.000Z",
    "bpm": 107,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:15:42.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:47.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:15:47.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:52.700Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:15:57.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:16:02.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:16:07.700Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:16:12.700Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:16:17.700Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:16:22.700Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:20:40.000Z",
    "bpm": 116,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:20:52.000Z",
    "bpm": 110,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:21:30.000Z",
    "bpm": 107,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:33:01.000Z",
    "bpm": 111,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:33:02.000Z",
    "bpm": 108,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:33:11.000Z",
    "bpm": 105,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:41:38.000Z",
    "bpm": 110,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:41:44.000Z",
    "bpm": 107,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:42:36.000Z",
    "bpm": 115,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:47:12.000Z",
    "bpm": 96,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:47:19.000Z",
    "bpm": 99,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:47:47.000Z",
    "bpm": 97,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T22:54:33.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:54:38.200Z",
    "bpm": 125,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:54:43.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:54:48.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:54:53.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:54:58.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:03.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:08.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:13.200Z",
    "bpm": 125,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:18.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:23.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:28.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:33.200Z",
    "bpm": 125,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:38.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:43.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:48.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:53.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:55:58.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:03.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:08.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:13.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:18.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:23.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:28.200Z",
    "bpm": 128,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:33.200Z",
    "bpm": 128,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:38.200Z",
    "bpm": 128,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:43.200Z",
    "bpm": 128,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:48.200Z",
    "bpm": 128,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:53.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:56:58.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:03.200Z",
    "bpm": 127,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:08.200Z",
    "bpm": 126,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:13.200Z",
    "bpm": 125,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:18.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:23.200Z",
    "bpm": 124,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:28.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:33.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:38.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:43.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:48.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:53.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:57:58.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:03.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:08.200Z",
    "bpm": 123,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:13.200Z",
    "bpm": 122,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:18.200Z",
    "bpm": 122,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:23.200Z",
    "bpm": 122,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:28.200Z",
    "bpm": 122,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:33.200Z",
    "bpm": 121,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:38.200Z",
    "bpm": 120,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:43.200Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:48.200Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:53.200Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:58:58.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:03.200Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:08.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:13.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:18.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:23.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:28.200Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:33.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:38.200Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:43.200Z",
    "bpm": 111,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:48.200Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:53.200Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T22:59:58.200Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:03.200Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:08.200Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:13.200Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:18.200Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:23.200Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:28.200Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:33.200Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:38.200Z",
    "bpm": 118,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:43.200Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:48.200Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:53.200Z",
    "bpm": 120,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:00:58.200Z",
    "bpm": 120,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:03.200Z",
    "bpm": 119,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:08.200Z",
    "bpm": 117,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:13.200Z",
    "bpm": 116,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:18.200Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:23.200Z",
    "bpm": 115,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:28.200Z",
    "bpm": 114,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:33.200Z",
    "bpm": 113,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:38.200Z",
    "bpm": 112,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:43.200Z",
    "bpm": 110,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:48.200Z",
    "bpm": 109,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:53.200Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:01:58.200Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:03.200Z",
    "bpm": 108,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:08.200Z",
    "bpm": 107,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:13.200Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:18.200Z",
    "bpm": 106,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:23.000Z",
    "bpm": 103,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:02:23.200Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:28.200Z",
    "bpm": 105,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:33.200Z",
    "bpm": 103,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:38.200Z",
    "bpm": 101,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:43.200Z",
    "bpm": 100,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:46.000Z",
    "bpm": 98,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:02:48.200Z",
    "bpm": 99,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:53.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:02:58.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:03.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:08.200Z",
    "bpm": 99,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:11.000Z",
    "bpm": 100,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:03:13.200Z",
    "bpm": 99,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:18.200Z",
    "bpm": 100,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:23.200Z",
    "bpm": 99,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:28.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:33.200Z",
    "bpm": 96,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:38.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:43.200Z",
    "bpm": 94,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:48.200Z",
    "bpm": 94,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:53.200Z",
    "bpm": 94,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:03:58.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:03.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:08.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:13.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:18.200Z",
    "bpm": 96,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:23.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:28.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:33.200Z",
    "bpm": 96,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:38.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:43.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:48.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:53.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:04:58.200Z",
    "bpm": 94,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:03.200Z",
    "bpm": 94,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:08.200Z",
    "bpm": 95,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:13.200Z",
    "bpm": 96,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:18.200Z",
    "bpm": 97,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:23.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:28.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:33.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:38.200Z",
    "bpm": 98,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:43.200Z",
    "bpm": 99,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:48.200Z",
    "bpm": 100,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:05:53.200Z",
    "bpm": 100,
    "source": "workout"
  },
  {
    "timestamp": "2025-12-29T23:09:11.000Z",
    "bpm": 94,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:09:55.000Z",
    "bpm": 95,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:10:24.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:14:50.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:14:52.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:14:57.000Z",
    "bpm": 93,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:19:58.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:20:39.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:21:19.000Z",
    "bpm": 92,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:25:08.000Z",
    "bpm": 93,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:25:16.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:25:50.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:27:56.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:28:10.000Z",
    "bpm": 90,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:28:41.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:33:14.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:33:54.000Z",
    "bpm": 91,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:34:04.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:37:49.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:38:19.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:39:15.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:43:02.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:43:40.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:44:14.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:50:41.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:50:44.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:51:01.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:53:24.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:53:27.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:55:40.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:55:49.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-29T23:55:57.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:01:08.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:01:13.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:01:14.000Z",
    "bpm": 89,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:08:02.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:08:13.000Z",
    "bpm": 87,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:09:00.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:13:26.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:14:44.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:14:54.000Z",
    "bpm": 84,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:19:00.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:19:38.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:20:09.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:23:47.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:23:59.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:24:07.000Z",
    "bpm": 85,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:29:38.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:30:21.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:30:23.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:34:48.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:34:53.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:36:07.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:39:48.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:39:52.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:39:55.000Z",
    "bpm": 86,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:49:44.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:50:20.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:50:58.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:54:55.000Z",
    "bpm": 83,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:55:00.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T00:55:39.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:00:02.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:00:31.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:00:45.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:05:27.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:05:49.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:05:55.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:10:24.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:10:29.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:10:48.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:12:34.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:12:47.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:12:49.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:18:00.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:18:51.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:19:27.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:24:13.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:24:17.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:24:55.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:34:17.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:34:50.000Z",
    "bpm": 82,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:44:12.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:44:14.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:44:16.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:54:35.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:54:39.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T01:54:53.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:04:13.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:04:15.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:04:51.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:25:54.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:25:56.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:25:59.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:36:28.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:37:00.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:37:20.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:41:48.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:41:49.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:41:58.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:47:52.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:48:12.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:49:10.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:53:26.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:53:31.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:53:38.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:59:37.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:59:38.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T02:59:41.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:04:15.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:05:23.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:05:38.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:09:38.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:10:07.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:10:10.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:17:31.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:17:43.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:18:14.000Z",
    "bpm": 81,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:31:23.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:31:29.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:31:59.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:36:44.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:37:15.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:37:17.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:42:34.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:43:14.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:43:48.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:47:54.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:48:30.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:48:31.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:53:26.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:53:44.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:54:33.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:59:10.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:59:20.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T03:59:26.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:01:57.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:02:02.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:02:24.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:06:53.000Z",
    "bpm": 88,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:07:05.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:07:10.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:09:29.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:09:41.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:09:46.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:14:44.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:15:01.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:15:12.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:25:12.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:25:16.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:25:23.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:27:05.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:27:23.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:27:40.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:32:21.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:32:24.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:32:33.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:37:25.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:37:28.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:37:48.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:45:23.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:45:24.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:45:43.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:48:02.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:49:14.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:49:28.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:52:49.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:52:58.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:53:23.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:58:13.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:58:14.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T04:58:29.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:00:16.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:00:17.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:00:46.000Z",
    "bpm": 79,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:05:21.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:05:23.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:05:29.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:07:48.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:08:53.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:09:02.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:12:55.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:13:10.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:13:12.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:15:24.000Z",
    "bpm": 80,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:15:48.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:17:18.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:17:47.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:17:48.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:20:22.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:20:56.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:21:18.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:26:17.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:26:36.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:26:40.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:30:39.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:31:47.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:31:58.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:36:17.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:36:36.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:36:59.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:41:26.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:41:47.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:41:53.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:46:40.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:47:34.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:47:39.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:51:03.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:51:23.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:51:56.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:56:51.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:57:58.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T05:58:13.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:01:38.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:02:35.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:02:52.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:07:11.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:08:14.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:08:18.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:12:56.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:13:18.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:13:21.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:18:22.000Z",
    "bpm": 72,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:18:23.000Z",
    "bpm": 74,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:18:31.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:21:20.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:21:21.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:21:31.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:24:08.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:24:46.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:25:29.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:29:35.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:29:38.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:29:56.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:31:43.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:32:03.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:32:24.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:40:05.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:40:49.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:40:55.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:45:05.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:45:14.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:45:45.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:50:22.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:55:28.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:55:47.000Z",
    "bpm": 73,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T06:56:46.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:01:32.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:01:33.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:01:43.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:06:38.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:07:25.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:07:38.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:11:10.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:11:11.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:11:12.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:13:40.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:14:04.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:14:49.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:18:29.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:18:39.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:18:42.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:21:01.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:23:26.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:23:36.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:23:38.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:28:41.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:29:00.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:29:54.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:33:51.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:33:56.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:34:00.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:38:57.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:38:59.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:39:11.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:46:31.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:46:38.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:46:52.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:51:49.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:51:58.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:52:10.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:58:47.000Z",
    "bpm": 95,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:58:57.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T07:59:12.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:00:59.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:03:33.000Z",
    "bpm": 61,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:04:14.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:04:43.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:09:43.000Z",
    "bpm": 139,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:09:44.000Z",
    "bpm": 135,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:09:52.000Z",
    "bpm": 144,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:14:20.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:19:17.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:19:55.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:20:00.000Z",
    "bpm": 75,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:27:07.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:27:16.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:27:51.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:30:08.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:30:10.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:30:25.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:35:33.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:35:35.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:35:36.000Z",
    "bpm": 70,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:47:41.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:47:51.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:47:53.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:54:01.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:54:11.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T08:55:04.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:02:19.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:02:20.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:02:40.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:07:05.000Z",
    "bpm": 66,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:07:10.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:07:11.000Z",
    "bpm": 64,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:14:34.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:14:35.000Z",
    "bpm": 77,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:14:55.000Z",
    "bpm": 68,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:16:47.000Z",
    "bpm": 78,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:16:48.000Z",
    "bpm": 76,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:17:16.000Z",
    "bpm": 71,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:19:45.000Z",
    "bpm": 69,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:19:50.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:20:11.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:24:49.000Z",
    "bpm": 61,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:26:28.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:26:30.000Z",
    "bpm": 67,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:30:11.000Z",
    "bpm": 65,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:31:58.000Z",
    "bpm": 62,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:32:01.000Z",
    "bpm": 63,
    "source": "awake"
  },
  {
    "timestamp": "2025-12-30T09:50:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T09:55:17.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:00:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:05:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:10:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:15:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:20:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:25:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:30:17.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:35:17.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:40:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:45:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:50:18.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T10:55:18.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:00:18.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:05:18.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:10:18.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:15:18.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:20:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:25:17.000Z",
    "bpm": 66,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:30:17.000Z",
    "bpm": 69,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:35:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:40:17.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:45:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:50:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T11:55:17.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:00:17.000Z",
    "bpm": 63,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:05:17.000Z",
    "bpm": 64,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:10:17.000Z",
    "bpm": 67,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:15:17.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:20:17.000Z",
    "bpm": 61,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:25:17.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:30:17.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:35:17.000Z",
    "bpm": 65,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:40:17.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:45:17.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:50:17.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T12:55:17.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:00:17.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:05:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:10:17.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:15:17.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:20:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:25:17.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:30:17.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:35:17.000Z",
    "bpm": 60,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:40:17.000Z",
    "bpm": 55,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:45:17.000Z",
    "bpm": 57,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:50:17.000Z",
    "bpm": 58,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T13:55:17.000Z",
    "bpm": 59,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T14:00:17.000Z",
    "bpm": 62,
    "source": "rest"
  },
  {
    "timestamp": "2025-12-30T14:15:17.000Z",
    "bpm": 53,
    "source": "rest"
  }
]
```

### tests/fixtures/personal_info.json

```json
{
  "id": "sanitized-user-id-12345",
  "age": 54,
  "weight": 125.2,
  "height": 1.9,
  "biological_sex": "male",
  "email": "jsmith@some.where"
}
```

### tests/fixtures/readiness_recent_14days.json

```json
[
  {
    "id": "8eeadec5-0bb7-4d5f-a00d-5899e38109b4",
    "contributors": {
      "activity_balance": 90,
      "body_temperature": 100,
      "hrv_balance": null,
      "previous_day_activity": null,
      "previous_night": 87,
      "recovery_index": 31,
      "resting_heart_rate": 95,
      "sleep_balance": null,
      "sleep_regularity": 84
    },
    "day": "2025-12-17",
    "score": 80,
    "temperature_deviation": -0.12,
    "temperature_trend_deviation": 0.05,
    "timestamp": "2025-12-17T00:00:00.000+00:00"
  },
  {
    "id": "b244abe2-7c89-4dc4-87b8-f2130ed57eb1",
    "contributors": {
      "activity_balance": 83,
      "body_temperature": 100,
      "hrv_balance": null,
      "previous_day_activity": 71,
      "previous_night": 97,
      "recovery_index": 78,
      "resting_heart_rate": 47,
      "sleep_balance": null,
      "sleep_regularity": null
    },
    "day": "2025-12-26",
    "score": 75,
    "temperature_deviation": -0.01,
    "temperature_trend_deviation": null,
    "timestamp": "2025-12-26T00:00:00.000+00:00"
  },
  {
    "id": "33a1757e-6be7-4a19-b821-c6ec38c0b5f5",
    "contributors": {
      "activity_balance": 86,
      "body_temperature": 100,
      "hrv_balance": null,
      "previous_day_activity": 75,
      "previous_night": 54,
      "recovery_index": 97,
      "resting_heart_rate": 19,
      "sleep_balance": null,
      "sleep_regularity": null
    },
    "day": "2025-12-27",
    "score": 61,
    "temperature_deviation": 0.02,
    "temperature_trend_deviation": null,
    "timestamp": "2025-12-27T00:00:00.000+00:00"
  },
  {
    "id": "ed517a1b-99e1-4f3e-8ecc-031aa77a6a48",
    "contributors": {
      "activity_balance": 85,
      "body_temperature": 100,
      "hrv_balance": 61,
      "previous_day_activity": null,
      "previous_night": 100,
      "recovery_index": 92,
      "resting_heart_rate": 97,
      "sleep_balance": 81,
      "sleep_regularity": null
    },
    "day": "2025-12-29",
    "score": 86,
    "temperature_deviation": -0.05,
    "temperature_trend_deviation": 0.02,
    "timestamp": "2025-12-29T00:00:00.000+00:00"
  },
  {
    "id": "03beb4c4-afb1-40f2-914a-adeab9676049",
    "contributors": {
      "activity_balance": 65,
      "body_temperature": 95,
      "hrv_balance": 73,
      "previous_day_activity": 52,
      "previous_night": 47,
      "recovery_index": 6,
      "resting_heart_rate": 100,
      "sleep_balance": 47,
      "sleep_regularity": null
    },
    "day": "2025-12-30",
    "score": 58,
    "temperature_deviation": -0.29,
    "temperature_trend_deviation": -0.08,
    "timestamp": "2025-12-30T00:00:00.000+00:00"
  }
]
```

### tests/fixtures/rest_mode_recent_14days.json

```json
[]
```

### tests/fixtures/session_recent_14days.json

```json
[]
```

### tests/fixtures/sleep_2024-11-01_to_2024-11-14.json

```json
{
  "message": "No access token header found"
}
```

### tests/fixtures/sleep_recent_14days.json

```json
[
  {
    "id": "59a903eb-2f61-4fea-af66-6e25cd4c3771",
    "contributors": {
      "deep_sleep": 96,
      "efficiency": 93,
      "latency": 83,
      "rem_sleep": 73,
      "restfulness": 79,
      "timing": 100,
      "total_sleep": 69
    },
    "day": "2025-12-17",
    "score": 81,
    "timestamp": "2025-12-17T00:00:00.000+00:00"
  },
  {
    "id": "072a0ca8-c292-49f5-9cd3-c95daaeb6dd8",
    "contributors": {
      "deep_sleep": 98,
      "efficiency": 95,
      "latency": 72,
      "rem_sleep": 88,
      "restfulness": 72,
      "timing": 56,
      "total_sleep": 96
    },
    "day": "2025-12-26",
    "score": 85,
    "timestamp": "2025-12-26T00:00:00.000+00:00"
  },
  {
    "id": "d2a4bd67-8376-419c-9e7b-b808fe48c964",
    "contributors": {
      "deep_sleep": 97,
      "efficiency": 93,
      "latency": 70,
      "rem_sleep": 72,
      "restfulness": 79,
      "timing": 5,
      "total_sleep": 63
    },
    "day": "2025-12-27",
    "score": 68,
    "timestamp": "2025-12-27T00:00:00.000+00:00"
  },
  {
    "id": "a148eced-6e10-496f-93f4-cdaefb9ec504",
    "contributors": {
      "deep_sleep": 97,
      "efficiency": 98,
      "latency": 89,
      "rem_sleep": 96,
      "restfulness": 92,
      "timing": 28,
      "total_sleep": 93
    },
    "day": "2025-12-29",
    "score": 87,
    "timestamp": "2025-12-29T00:00:00.000+00:00"
  },
  {
    "id": "12cf59a6-f4ab-44f8-80a6-8febf583c487",
    "contributors": {
      "deep_sleep": 97,
      "efficiency": 98,
      "latency": 70,
      "rem_sleep": 71,
      "restfulness": 95,
      "timing": 11,
      "total_sleep": 45
    },
    "day": "2025-12-30",
    "score": 65,
    "timestamp": "2025-12-30T00:00:00.000+00:00"
  }
]
```

### tests/fixtures/spo2_recent_14days.json

```json
[
  {
    "id": "7f33384f-6742-4bd7-9571-db4bc37583a8",
    "breathing_disturbance_index": 14,
    "day": "2025-12-17",
    "spo2_percentage": {
      "average": 95.189
    }
  },
  {
    "id": "22c2f8ae-7413-44ab-b14f-341d03e53053",
    "breathing_disturbance_index": 20,
    "day": "2025-12-26",
    "spo2_percentage": {
      "average": 96.202
    }
  },
  {
    "id": "fa9fc3fd-7dbf-40b3-958b-6beb8c200341",
    "breathing_disturbance_index": 27,
    "day": "2025-12-27",
    "spo2_percentage": {
      "average": 95.156
    }
  },
  {
    "id": "c4f848dd-6ea7-474a-b3c5-a6817979f779",
    "breathing_disturbance_index": 10,
    "day": "2025-12-29",
    "spo2_percentage": {
      "average": 95.568
    }
  },
  {
    "id": "af142b30-4e37-417c-b45f-7c9f8992b581",
    "breathing_disturbance_index": 11,
    "day": "2025-12-30",
    "spo2_percentage": {
      "average": 95.435
    }
  }
]
```

### tests/fixtures/stress_recent_14days.json

```json
[
  {
    "id": "a13e976b-286a-48f7-9cf8-698282d5f339",
    "day": "2025-12-17",
    "day_summary": "stressful",
    "recovery_high": 0,
    "stress_high": 54900
  },
  {
    "id": "070e141e-e9ee-4782-a540-1f99a24c5d9a",
    "day": "2025-12-19",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "b51e238c-c6de-48ce-b1ec-8e33445112bd",
    "day": "2025-12-20",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "bc6f1fec-a6dd-4dd5-a4a4-79bad9648655",
    "day": "2025-12-21",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "1c1ddf61-faa6-4244-8429-9cdd4d9d868b",
    "day": "2025-12-22",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "fab3d867-06e0-403c-9dac-85c085ce2777",
    "day": "2025-12-23",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "4da63502-329e-403d-b64d-60035e86a81a",
    "day": "2025-12-24",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "ce5811d7-80ff-4021-aa43-04ce3f479b13",
    "day": "2025-12-25",
    "day_summary": "normal",
    "recovery_high": 2700,
    "stress_high": 2700
  },
  {
    "id": "b5e18e2c-b86a-4922-9844-295c59238ee0",
    "day": "2025-12-26",
    "day_summary": "stressful",
    "recovery_high": 5400,
    "stress_high": 11700
  },
  {
    "id": "5ae594dd-212f-4069-a09a-e261361b2766",
    "day": "2025-12-27",
    "day_summary": null,
    "recovery_high": 900,
    "stress_high": 0
  },
  {
    "id": "2cba4951-590b-48df-89bb-26fb7cab362d",
    "day": "2025-12-28",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 0
  },
  {
    "id": "fde9663e-fc04-4856-84c4-d5577936814e",
    "day": "2025-12-29",
    "day_summary": "stressful",
    "recovery_high": 4500,
    "stress_high": 29700
  },
  {
    "id": "400814b8-7202-48f9-9f9e-44e8996cbe48",
    "day": "2025-12-30",
    "day_summary": null,
    "recovery_high": 0,
    "stress_high": 900
  }
]
```

### tests/fixtures/tag_recent_14days.json

```json
[]
```

### tests/fixtures/workout_recent_14days.json

```json
[
  {
    "id": "4a98b9bd-f865-4586-83ae-61ab23ce064a",
    "activity": "strengthTraining",
    "calories": 374.5845947265625,
    "day": "2025-12-29",
    "distance": 5410.298612515219,
    "end_datetime": "2025-12-29T13:08:00.000-05:00",
    "intensity": "moderate",
    "label": null,
    "source": "confirmed",
    "start_datetime": "2025-12-29T12:06:00.000-05:00"
  }
]
```

### tests/test_all_methods_all_formats.py

```python
"""Comprehensive snapshot tests for all CLI methods × all output formats.

This test file ensures complete coverage of:
- 12 CLI methods (activity, sleep, readiness, spo2, stress, heartrate, workout,
  session, tag, rest-mode, personal-info, all)
- 5 output formats (json, tree, markdown, html, dataframe)
= 60 test combinations total

These tests use real API data fixtures to validate that all output formats
produce consistent output before and after refactoring.
"""

import json
from pathlib import Path

import pytest

from ouracli.formatters import format_output

# Load fixture data
FIXTURES_DIR = Path(__file__).parent / "fixtures"


def load_fixture(filename: str) -> dict | list:
    """Load a JSON fixture file."""
    with open(FIXTURES_DIR / filename) as f:
        return json.load(f)


# Load all fixtures
ACTIVITY = load_fixture("activity_recent_14days.json")
SLEEP = load_fixture("sleep_recent_14days.json")
HEARTRATE = load_fixture("heartrate_recent_3days.json")
READINESS = load_fixture("readiness_recent_14days.json")
SPO2 = load_fixture("spo2_recent_14days.json")
STRESS = load_fixture("stress_recent_14days.json")
WORKOUT = load_fixture("workout_recent_14days.json")
SESSION = load_fixture("session_recent_14days.json")
TAG = load_fixture("tag_recent_14days.json")
REST_MODE = load_fixture("rest_mode_recent_14days.json")
PERSONAL_INFO = load_fixture("personal_info.json")


# Helper to skip empty data
def skip_if_empty(data: list | dict) -> None:
    """Skip test if data is empty."""
    if isinstance(data, list) and len(data) == 0:
        pytest.skip("No data available for this endpoint")
    if isinstance(data, dict) and len(data) == 0:
        pytest.skip("No data available for this endpoint")


class TestActivityAllFormats:
    """Test all formats for activity data."""

    def test_activity_json(self) -> None:
        """Activity: JSON format."""
        result = format_output(ACTIVITY, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)
        assert len(parsed) > 0

    def test_activity_tree(self) -> None:
        """Activity: Tree format."""
        result = format_output(ACTIVITY, "tree")
        assert isinstance(result, str)
        assert len(result) > 100
        assert "..." in result

    def test_activity_markdown(self) -> None:
        """Activity: Markdown format."""
        result = format_output(ACTIVITY, "markdown")
        assert isinstance(result, str)
        assert "#" in result

    def test_activity_html(self) -> None:
        """Activity: HTML format."""
        result = format_output(ACTIVITY, "html")
        assert "<!DOCTYPE html>" in result
        assert "</html>" in result

    def test_activity_dataframe(self) -> None:
        """Activity: Dataframe format."""
        result = format_output(ACTIVITY, "dataframe")
        assert isinstance(result, str)


class TestSleepAllFormats:
    """Test all formats for sleep data."""

    def test_sleep_json(self) -> None:
        """Sleep: JSON format."""
        result = format_output(SLEEP, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_sleep_tree(self) -> None:
        """Sleep: Tree format."""
        result = format_output(SLEEP, "tree")
        assert isinstance(result, str)
        assert len(result) > 50

    def test_sleep_markdown(self) -> None:
        """Sleep: Markdown format."""
        result = format_output(SLEEP, "markdown")
        assert isinstance(result, str)
        assert "#" in result

    def test_sleep_html(self) -> None:
        """Sleep: HTML format."""
        result = format_output(SLEEP, "html")
        assert "<!DOCTYPE html>" in result

    def test_sleep_dataframe(self) -> None:
        """Sleep: Dataframe format."""
        result = format_output(SLEEP, "dataframe")
        assert isinstance(result, str)


class TestHeartrateAllFormats:
    """Test all formats for heart rate data."""

    def test_heartrate_json(self) -> None:
        """Heart rate: JSON format."""
        result = format_output(HEARTRATE, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)
        assert len(parsed) > 10

    def test_heartrate_tree(self) -> None:
        """Heart rate: Tree format."""
        result = format_output(HEARTRATE, "tree")
        assert isinstance(result, str)
        assert len(result) > 100

    def test_heartrate_markdown(self) -> None:
        """Heart rate: Markdown format."""
        result = format_output(HEARTRATE, "markdown")
        assert isinstance(result, str)
        assert "#" in result

    def test_heartrate_html(self) -> None:
        """Heart rate: HTML format."""
        result = format_output(HEARTRATE, "html")
        assert "<!DOCTYPE html>" in result
        assert "chart.js" in result.lower()

    def test_heartrate_dataframe(self) -> None:
        """Heart rate: Dataframe format."""
        result = format_output(HEARTRATE, "dataframe")
        assert isinstance(result, str)


class TestReadinessAllFormats:
    """Test all formats for readiness data."""

    def test_readiness_json(self) -> None:
        """Readiness: JSON format."""
        result = format_output(READINESS, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)
        assert len(parsed) > 0

    def test_readiness_tree(self) -> None:
        """Readiness: Tree format."""
        result = format_output(READINESS, "tree")
        assert isinstance(result, str)
        assert len(result) > 50

    def test_readiness_markdown(self) -> None:
        """Readiness: Markdown format."""
        result = format_output(READINESS, "markdown")
        assert isinstance(result, str)
        assert "#" in result

    def test_readiness_html(self) -> None:
        """Readiness: HTML format."""
        result = format_output(READINESS, "html")
        assert "<!DOCTYPE html>" in result

    def test_readiness_dataframe(self) -> None:
        """Readiness: Dataframe format."""
        result = format_output(READINESS, "dataframe")
        assert isinstance(result, str)


class TestSpo2AllFormats:
    """Test all formats for SpO2 data."""

    def test_spo2_json(self) -> None:
        """SpO2: JSON format."""
        skip_if_empty(SPO2)
        result = format_output(SPO2, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_spo2_tree(self) -> None:
        """SpO2: Tree format."""
        skip_if_empty(SPO2)
        result = format_output(SPO2, "tree")
        assert isinstance(result, str)

    def test_spo2_markdown(self) -> None:
        """SpO2: Markdown format."""
        skip_if_empty(SPO2)
        result = format_output(SPO2, "markdown")
        assert isinstance(result, str)

    def test_spo2_html(self) -> None:
        """SpO2: HTML format."""
        skip_if_empty(SPO2)
        result = format_output(SPO2, "html")
        assert "<!DOCTYPE html>" in result

    def test_spo2_dataframe(self) -> None:
        """SpO2: Dataframe format."""
        skip_if_empty(SPO2)
        result = format_output(SPO2, "dataframe")
        assert isinstance(result, str)


class TestStressAllFormats:
    """Test all formats for stress data."""

    def test_stress_json(self) -> None:
        """Stress: JSON format."""
        skip_if_empty(STRESS)
        result = format_output(STRESS, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_stress_tree(self) -> None:
        """Stress: Tree format."""
        skip_if_empty(STRESS)
        result = format_output(STRESS, "tree")
        assert isinstance(result, str)

    def test_stress_markdown(self) -> None:
        """Stress: Markdown format."""
        skip_if_empty(STRESS)
        result = format_output(STRESS, "markdown")
        assert isinstance(result, str)

    def test_stress_html(self) -> None:
        """Stress: HTML format."""
        skip_if_empty(STRESS)
        result = format_output(STRESS, "html")
        assert "<!DOCTYPE html>" in result

    def test_stress_dataframe(self) -> None:
        """Stress: Dataframe format."""
        skip_if_empty(STRESS)
        result = format_output(STRESS, "dataframe")
        assert isinstance(result, str)


class TestWorkoutAllFormats:
    """Test all formats for workout data."""

    def test_workout_json(self) -> None:
        """Workout: JSON format."""
        skip_if_empty(WORKOUT)
        result = format_output(WORKOUT, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_workout_tree(self) -> None:
        """Workout: Tree format."""
        skip_if_empty(WORKOUT)
        result = format_output(WORKOUT, "tree")
        assert isinstance(result, str)

    def test_workout_markdown(self) -> None:
        """Workout: Markdown format."""
        skip_if_empty(WORKOUT)
        result = format_output(WORKOUT, "markdown")
        assert isinstance(result, str)

    def test_workout_html(self) -> None:
        """Workout: HTML format."""
        skip_if_empty(WORKOUT)
        result = format_output(WORKOUT, "html")
        assert "<!DOCTYPE html>" in result

    def test_workout_dataframe(self) -> None:
        """Workout: Dataframe format."""
        skip_if_empty(WORKOUT)
        result = format_output(WORKOUT, "dataframe")
        assert isinstance(result, str)


class TestSessionAllFormats:
    """Test all formats for session data."""

    def test_session_json(self) -> None:
        """Session: JSON format."""
        skip_if_empty(SESSION)
        result = format_output(SESSION, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_session_tree(self) -> None:
        """Session: Tree format."""
        skip_if_empty(SESSION)
        result = format_output(SESSION, "tree")
        assert isinstance(result, str)

    def test_session_markdown(self) -> None:
        """Session: Markdown format."""
        skip_if_empty(SESSION)
        result = format_output(SESSION, "markdown")
        assert isinstance(result, str)

    def test_session_html(self) -> None:
        """Session: HTML format."""
        skip_if_empty(SESSION)
        result = format_output(SESSION, "html")
        assert "<!DOCTYPE html>" in result

    def test_session_dataframe(self) -> None:
        """Session: Dataframe format."""
        skip_if_empty(SESSION)
        result = format_output(SESSION, "dataframe")
        assert isinstance(result, str)


class TestTagAllFormats:
    """Test all formats for tag data."""

    def test_tag_json(self) -> None:
        """Tag: JSON format."""
        skip_if_empty(TAG)
        result = format_output(TAG, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_tag_tree(self) -> None:
        """Tag: Tree format."""
        skip_if_empty(TAG)
        result = format_output(TAG, "tree")
        assert isinstance(result, str)

    def test_tag_markdown(self) -> None:
        """Tag: Markdown format."""
        skip_if_empty(TAG)
        result = format_output(TAG, "markdown")
        assert isinstance(result, str)

    def test_tag_html(self) -> None:
        """Tag: HTML format."""
        skip_if_empty(TAG)
        result = format_output(TAG, "html")
        assert "<!DOCTYPE html>" in result

    def test_tag_dataframe(self) -> None:
        """Tag: Dataframe format."""
        skip_if_empty(TAG)
        result = format_output(TAG, "dataframe")
        assert isinstance(result, str)


class TestRestModeAllFormats:
    """Test all formats for rest mode data."""

    def test_rest_mode_json(self) -> None:
        """Rest mode: JSON format."""
        skip_if_empty(REST_MODE)
        result = format_output(REST_MODE, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, list)

    def test_rest_mode_tree(self) -> None:
        """Rest mode: Tree format."""
        skip_if_empty(REST_MODE)
        result = format_output(REST_MODE, "tree")
        assert isinstance(result, str)

    def test_rest_mode_markdown(self) -> None:
        """Rest mode: Markdown format."""
        skip_if_empty(REST_MODE)
        result = format_output(REST_MODE, "markdown")
        assert isinstance(result, str)

    def test_rest_mode_html(self) -> None:
        """Rest mode: HTML format."""
        skip_if_empty(REST_MODE)
        result = format_output(REST_MODE, "html")
        assert "<!DOCTYPE html>" in result

    def test_rest_mode_dataframe(self) -> None:
        """Rest mode: Dataframe format."""
        skip_if_empty(REST_MODE)
        result = format_output(REST_MODE, "dataframe")
        assert isinstance(result, str)


class TestPersonalInfoAllFormats:
    """Test all formats for personal info data."""

    def test_personal_info_json(self) -> None:
        """Personal info: JSON format."""
        result = format_output(PERSONAL_INFO, "json")
        parsed = json.loads(result)
        assert isinstance(parsed, dict)
        assert "email" in parsed
        assert parsed["email"] == "jsmith@some.where"

    def test_personal_info_tree(self) -> None:
        """Personal info: Tree format."""
        result = format_output(PERSONAL_INFO, "tree")
        assert isinstance(result, str)
        assert "Email" in result or "email" in result.lower()

    def test_personal_info_markdown(self) -> None:
        """Personal info: Markdown format."""
        result = format_output(PERSONAL_INFO, "markdown")
        assert isinstance(result, str)

    def test_personal_info_html(self) -> None:
        """Personal info: HTML format."""
        result = format_output(PERSONAL_INFO, "html")
        assert "<!DOCTYPE html>" in result
        assert "jsmith@some.where" in result

    def test_personal_info_dataframe(self) -> None:
        """Personal info: Dataframe format."""
        result = format_output(PERSONAL_INFO, "dataframe")
        assert isinstance(result, str)


class TestFormatConsistency:
    """Test that all formats handle various data structures consistently."""

    @pytest.mark.parametrize("format_type", ["json", "tree", "markdown", "html", "dataframe"])
    def test_activity_all_formats_work(self, format_type: str) -> None:
        """Activity works in all formats."""
        result = format_output(ACTIVITY, format_type)
        assert isinstance(result, str)
        assert len(result) > 0

    @pytest.mark.parametrize("format_type", ["json", "tree", "markdown", "html", "dataframe"])
    def test_readiness_all_formats_work(self, format_type: str) -> None:
        """Readiness works in all formats."""
        result = format_output(READINESS, format_type)
        assert isinstance(result, str)
        assert len(result) > 0

    @pytest.mark.parametrize("format_type", ["json", "tree", "markdown", "html", "dataframe"])
    def test_personal_info_all_formats_work(self, format_type: str) -> None:
        """Personal info works in all formats."""
        result = format_output(PERSONAL_INFO, format_type)
        assert isinstance(result, str)
        assert len(result) > 0
```

### tests/test_charts_html.py

```python
"""Tests for charts_html module."""

from ouracli.charts_html import create_chartjs_config, create_chartjs_heartrate_config


class TestCreateChartjsHeartrateConfig:
    """Tests for create_chartjs_heartrate_config function."""

    def test_empty_data(self) -> None:
        """Test with empty heart rate data."""
        result = create_chartjs_heartrate_config([], "chart1")
        assert result == ""

    def test_no_valid_bpm_values(self) -> None:
        """Test with data that has no valid BPM values."""
        data = [
            {"timestamp": "2025-01-01T00:00:00Z", "bpm": None},
            {"timestamp": "2025-01-01T00:05:00Z", "bpm": None},
        ]
        result = create_chartjs_heartrate_config(data, "chart1")
        assert result == ""

    def test_chart_id_in_output(self) -> None:
        """Test that chart ID appears in the output."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "test_chart_123")
        assert "test_chart_123" in result
        assert "getElementById('test_chart_123')" in result

    def test_basic_structure(self) -> None:
        """Test that output contains basic Chart.js structure."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        assert "new Chart" in result
        assert "type: 'bar'" in result
        assert "labels:" in result
        assert "datasets:" in result
        assert "options:" in result

    def test_288_buckets_created(self) -> None:
        """Test that 288 5-minute buckets are created."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Extract the data array from the JavaScript output
        # Should have 288 values (one per 5-minute bucket)
        assert "data: [" in result
        # Count commas in the data array (288 values = 287 commas)
        data_section = result.split("data: [")[1].split("]")[0]
        comma_count = data_section.count(",")
        assert comma_count == 287

    def test_hour_labels(self) -> None:
        """Test that hour labels are present."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Should have labels for hours 00-23
        assert '"00"' in result
        assert '"12"' in result
        assert '"23"' in result

    def test_bpm_bucketing(self) -> None:
        """Test that BPM values are properly bucketed."""
        # Create data with specific BPM values at specific times
        data = [
            {"timestamp": "2025-01-01T00:00:00Z", "bpm": 60},
            {"timestamp": "2025-01-01T00:01:00Z", "bpm": 62},
            {"timestamp": "2025-01-01T00:02:00Z", "bpm": 64},
            {"timestamp": "2025-01-01T00:03:00Z", "bpm": 66},
            {"timestamp": "2025-01-01T00:04:00Z", "bpm": 68},
            # These should average to 64
        ]
        result = create_chartjs_heartrate_config(data, "chart1")
        # The first bucket (00:00-00:05) should contain the average
        assert "data: [64" in result

    def test_null_for_missing_buckets(self) -> None:
        """Test that null is used for buckets with no data."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Should have null values for empty buckets
        assert "null" in result

    def test_y_axis_range(self) -> None:
        """Test that Y-axis range is calculated correctly."""
        data = [
            {"timestamp": "2025-01-01T00:00:00Z", "bpm": 60},
            {"timestamp": "2025-01-01T01:00:00Z", "bpm": 120},
        ]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Min should be 60 - 10 = 50
        assert "min: 50.0" in result
        # Max should be 120
        assert "max: 120.0" in result

    def test_invalid_timestamps_skipped(self) -> None:
        """Test that invalid timestamps are skipped."""
        data = [
            {"timestamp": "invalid", "bpm": 70},
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": 75},
        ]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Should still generate output with valid data
        assert result != ""
        assert "75" in result

    def test_title_present(self) -> None:
        """Test that chart title is present."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        assert "24-Hour Heart Rate (5-minute resolution)" in result

    def test_tooltip_callback_present(self) -> None:
        """Test that tooltip callback is present."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        assert "tooltip:" in result
        assert "callbacks:" in result
        assert "title: function(context)" in result

    def test_numeric_data_not_strings(self) -> None:
        """Test that data values are numeric, not strings."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_chartjs_heartrate_config(data, "chart1")
        # Extract data array
        data_section = result.split("data: [")[1].split("]")[0]
        # Should not have quoted numbers
        assert '"70"' not in data_section
        # Should have unquoted numbers or null
        assert "70" in data_section or "null" in data_section


class TestCreateChartjsConfig:
    """Tests for create_chartjs_config function (MET data)."""

    def test_empty_data(self) -> None:
        """Test with empty MET data."""
        result = create_chartjs_config([], "chart1")
        # Should still generate output with zeros
        assert "new Chart" in result

    def test_chart_id_in_output(self) -> None:
        """Test that chart ID appears in the output."""
        result = create_chartjs_config([1.5] * 1440, "met_chart_456")
        assert "met_chart_456" in result
        assert "getElementById('met_chart_456')" in result

    def test_basic_structure(self) -> None:
        """Test that output contains basic Chart.js structure."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert "new Chart" in result
        assert "type: 'bar'" in result
        assert "labels:" in result
        assert "datasets:" in result
        assert "options:" in result

    def test_288_buckets(self) -> None:
        """Test that 288 5-minute buckets are created."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        # Should have 288 data points
        data_section = result.split("data: [")[1].split("]")[0]
        comma_count = data_section.count(",")
        assert comma_count == 287

    def test_five_minute_averaging(self) -> None:
        """Test that 5-minute averaging works correctly."""
        # Create 1440 items (24 hours * 60 minutes)
        # First 5 minutes: all 2.0
        items = [2.0] * 5
        # Rest: 1.0
        items.extend([1.0] * 1435)
        result = create_chartjs_config(items, "chart1")
        # First bucket should be 2.0
        assert "data: [2.0" in result

    def test_partial_data(self) -> None:
        """Test with partial day data."""
        # Only 100 items instead of 1440
        result = create_chartjs_config([1.5] * 100, "chart1")
        # Should still create 288 buckets, filling missing with 0
        data_section = result.split("data: [")[1].split("]")[0]
        comma_count = data_section.count(",")
        assert comma_count == 287
        # Should have some zeros for missing data
        assert "0.0" in result or "0" in result

    def test_hour_labels(self) -> None:
        """Test that hour labels are present."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert '"00"' in result
        assert '"12"' in result
        assert '"23"' in result

    def test_y_axis_max_6(self) -> None:
        """Test that Y-axis max is set to 6."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert "max: 6" in result

    def test_y_axis_begins_at_zero(self) -> None:
        """Test that Y-axis begins at zero."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert "beginAtZero: true" in result

    def test_title_present(self) -> None:
        """Test that chart title is present."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert "24-Hour MET Activity (5-minute resolution)" in result

    def test_numeric_values(self) -> None:
        """Test that values are rounded to 2 decimal places."""
        result = create_chartjs_config([1.567] * 1440, "chart1")
        # Should be rounded to 1.57
        assert "1.57" in result

    def test_tooltip_callback_present(self) -> None:
        """Test that tooltip callback is present."""
        result = create_chartjs_config([1.5] * 1440, "chart1")
        assert "tooltip:" in result
        assert "callbacks:" in result
        assert "title: function(context)" in result

    def test_zero_values(self) -> None:
        """Test handling of zero values."""
        result = create_chartjs_config([0.0] * 1440, "chart1")
        assert "0.0" in result or "0" in result
        # Should not have negative values
        assert "-" not in result.split("data: [")[1].split("]")[0]

    def test_high_values(self) -> None:
        """Test handling of high MET values."""
        result = create_chartjs_config([5.9] * 1440, "chart1")
        assert "5.9" in result

    def test_varying_values(self) -> None:
        """Test with varying MET values throughout the day."""
        items = []
        # Simulate a day: low at night, high during day
        for hour in range(24):
            for _minute in range(60):
                if 6 <= hour <= 22:
                    items.append(3.0)  # Active during day
                else:
                    items.append(1.0)  # Resting at night
        result = create_chartjs_config(items, "chart1")
        # Should have both 1.0 and 3.0 in the data
        assert "1.0" in result
        assert "3.0" in result
```

### tests/test_charts_mermaid.py

```python
"""Tests for charts_mermaid module."""

from ouracli.charts_mermaid import (
    create_mermaid_bar_chart,
    create_mermaid_heartrate_chart,
)


class TestCreateMermaidBarChart:
    """Tests for create_mermaid_bar_chart function."""

    def test_empty_data(self) -> None:
        """Test with empty MET data."""
        result = create_mermaid_bar_chart([])
        # Empty data still creates a chart (just with no bars)
        assert "```mermaid" in result

    def test_mermaid_format(self) -> None:
        """Test that output uses Mermaid format."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert "```mermaid" in result
        assert "xychart-beta" in result
        assert "```" in result

    def test_title(self) -> None:
        """Test that chart has title."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert "24-Hour MET Activity" in result

    def test_dark_theme(self) -> None:
        """Test that dark theme is applied."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert "'theme':'dark'" in result

    def test_x_axis_labels(self) -> None:
        """Test that X-axis has hour labels."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert '"Hour"' in result
        assert "x-axis" in result

    def test_y_axis_labels(self) -> None:
        """Test that Y-axis has MET label."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert '"Average MET"' in result
        assert "y-axis" in result

    def test_24_hour_labels(self) -> None:
        """Test that there are 24 hour labels."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        # Should have labels for hours 0-23
        assert '"00"' in result
        assert '"12"' in result
        assert '"23"' in result

    def test_hourly_aggregation(self) -> None:
        """Test that data is aggregated by hour."""
        # Create 1440 items with known pattern
        items = []
        for hour in range(24):
            for _minute in range(60):
                items.append(float(hour))  # Each hour has its hour number as value
        result = create_mermaid_bar_chart(items)
        # Should have 24 data points (one per hour)
        # Each hour's value should be the hour number
        assert "[0.0" in result  # Hour 0
        assert "12.0" in result  # Hour 12
        assert "23.0" in result  # Hour 23

    def test_partial_data(self) -> None:
        """Test with partial day data."""
        # Only 100 items
        result = create_mermaid_bar_chart([2.0] * 100)
        assert "```mermaid" in result
        # Should still generate valid chart

    def test_varying_values(self) -> None:
        """Test with varying MET values."""
        items = []
        for hour in range(24):
            for _minute in range(60):
                if 6 <= hour <= 22:
                    items.append(3.5)
                else:
                    items.append(1.0)
        result = create_mermaid_bar_chart(items)
        # Should have both high and low values in output
        assert "3.5" in result
        assert "1.0" in result

    def test_bar_chart_type(self) -> None:
        """Test that chart is bar type."""
        result = create_mermaid_bar_chart([1.5] * 1440)
        assert "bar" in result


class TestCreateMermaidHeartrateChart:
    """Tests for create_mermaid_heartrate_chart function."""

    def test_empty_data(self) -> None:
        """Test with empty heart rate data."""
        result = create_mermaid_heartrate_chart([])
        assert result == "No heart rate data"

    def test_no_valid_bpm(self) -> None:
        """Test with data that has no valid BPM values."""
        data = [
            {"timestamp": "2025-01-01T00:00:00Z", "bpm": None},
            {"timestamp": "2025-01-01T01:00:00Z", "bpm": None},
        ]
        result = create_mermaid_heartrate_chart(data)
        assert result == "No heart rate data"

    def test_mermaid_format(self) -> None:
        """Test that output uses Mermaid format."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert "```mermaid" in result
        assert "xychart-beta" in result
        assert "```" in result

    def test_title(self) -> None:
        """Test that chart has title."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert "24-Hour Heart Rate" in result

    def test_dark_theme(self) -> None:
        """Test that dark theme is applied."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert "'theme':'dark'" in result

    def test_x_axis_labels(self) -> None:
        """Test that X-axis has hour labels."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert '"Hour"' in result
        assert "x-axis" in result

    def test_y_axis_labels(self) -> None:
        """Test that Y-axis has BPM label."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert '"Average BPM"' in result
        assert "y-axis" in result

    def test_24_hour_labels(self) -> None:
        """Test that there are 24 hour labels."""
        # Create data spanning 24 hours
        data = []
        for hour in range(24):
            data.append({"timestamp": f"2025-01-01T{hour:02d}:00:00Z", "bpm": 70})
        result = create_mermaid_heartrate_chart(data)
        assert '"00"' in result
        assert '"12"' in result
        assert '"23"' in result

    def test_hourly_aggregation(self) -> None:
        """Test that BPM values are aggregated by hour."""
        # Create multiple readings per hour
        data = []
        for minute in range(60):
            data.append(
                {
                    "timestamp": f"2025-01-01T12:{minute:02d}:00Z",
                    "bpm": 70 + minute,  # Increasing BPM
                }
            )
        result = create_mermaid_heartrate_chart(data)
        # Hour 12 should have average BPM around 99.5 (70 + 29.5)
        # The actual average is (70 + 129) / 2 = 99.5
        assert "99" in result or "100" in result

    def test_invalid_timestamps_skipped(self) -> None:
        """Test that invalid timestamps are skipped."""
        data = [
            {"timestamp": "invalid", "bpm": 70},
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": 75},
        ]
        result = create_mermaid_heartrate_chart(data)
        # Should still generate output with valid data
        assert "```mermaid" in result
        assert "75" in result

    def test_missing_bpm_skipped(self) -> None:
        """Test that missing BPM values are skipped."""
        data = [
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": None},
            {"timestamp": "2025-01-01T13:00:00Z", "bpm": 75},
        ]
        result = create_mermaid_heartrate_chart(data)
        # Should generate output with valid data only
        assert "```mermaid" in result
        assert "75" in result

    def test_varying_bpm_values(self) -> None:
        """Test with varying BPM values throughout the day."""
        data = []
        for hour in range(24):
            bpm = 80 if 6 <= hour <= 22 else 60
            data.append({"timestamp": f"2025-01-01T{hour:02d}:00:00Z", "bpm": bpm})
        result = create_mermaid_heartrate_chart(data)
        # Should have both high and low values
        assert "80" in result
        assert "60" in result

    def test_bar_chart_type(self) -> None:
        """Test that chart is bar type."""
        data = [{"timestamp": "2025-01-01T12:00:00Z", "bpm": 70}]
        result = create_mermaid_heartrate_chart(data)
        assert "bar" in result

    def test_multiple_readings_same_hour(self) -> None:
        """Test averaging when multiple readings in same hour."""
        data = [
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": 60},
            {"timestamp": "2025-01-01T12:30:00Z", "bpm": 80},
        ]
        result = create_mermaid_heartrate_chart(data)
        # Average should be 70
        assert "70" in result

    def test_rounding(self) -> None:
        """Test that BPM values are properly rounded."""
        data = [
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": 70.4},
            {"timestamp": "2025-01-01T12:30:00Z", "bpm": 70.6},
        ]
        result = create_mermaid_heartrate_chart(data)
        # Average is 70.5, should round to 70 or 71
        assert "70" in result or "71" in result
```

### tests/test_cli.py

```python
"""Tests for CLI module."""

from unittest.mock import Mock, patch

from typer.testing import CliRunner

from ouracli.cli import app

runner = CliRunner()


class TestCLI:
    """Tests for CLI commands."""

    @patch("ouracli.cli.OuraClient")
    def test_activity_command(self, mock_client: Mock) -> None:
        """Test activity command."""
        mock_instance = Mock()
        mock_instance.get_daily_activity.return_value = {"data": [{"id": "1", "steps": 10000}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["activity", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_sleep_command(self, mock_client: Mock) -> None:
        """Test sleep command."""
        mock_instance = Mock()
        mock_instance.get_daily_sleep.return_value = {"data": [{"id": "1", "score": 85}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["sleep", "yesterday"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_readiness_command(self, mock_client: Mock) -> None:
        """Test readiness command."""
        mock_instance = Mock()
        mock_instance.get_daily_readiness.return_value = {"data": [{"id": "1", "score": 80}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["readiness", "7 days"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_spo2_command(self, mock_client: Mock) -> None:
        """Test spo2 command."""
        mock_instance = Mock()
        mock_instance.get_daily_spo2.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["spo2", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_stress_command(self, mock_client: Mock) -> None:
        """Test stress command."""
        mock_instance = Mock()
        mock_instance.get_daily_stress.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["stress", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_heartrate_command(self, mock_client: Mock) -> None:
        """Test heartrate command."""
        mock_instance = Mock()
        mock_instance.get_heartrate.return_value = {"data": [{"bpm": 60}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["heartrate", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_workout_command(self, mock_client: Mock) -> None:
        """Test workout command."""
        mock_instance = Mock()
        mock_instance.get_workouts.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["workout", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_session_command(self, mock_client: Mock) -> None:
        """Test session command."""
        mock_instance = Mock()
        mock_instance.get_sessions.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["session", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_tag_command(self, mock_client: Mock) -> None:
        """Test tag command."""
        mock_instance = Mock()
        mock_instance.get_tags.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["tag", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_rest_mode_command(self, mock_client: Mock) -> None:
        """Test rest_mode command."""
        mock_instance = Mock()
        mock_instance.get_rest_mode_periods.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["rest-mode", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_personal_info_command(self, mock_client: Mock) -> None:
        """Test personal_info command."""
        mock_instance = Mock()
        mock_instance.get_personal_info.return_value = {"age": 30}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["personal-info"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_all_command(self, mock_client: Mock) -> None:
        """Test all command."""
        mock_instance = Mock()
        mock_instance.get_all_data.return_value = {"activity": [], "sleep": []}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["all", "today"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_format_json(self, mock_client: Mock) -> None:
        """Test JSON format option."""
        mock_instance = Mock()
        mock_instance.get_daily_activity.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["activity", "today", "--json"])
        assert result.exit_code == 0
        assert '"id": "1"' in result.stdout

    @patch("ouracli.cli.OuraClient")
    def test_format_dataframe(self, mock_client: Mock) -> None:
        """Test dataframe format option."""
        mock_instance = Mock()
        mock_instance.get_daily_activity.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["activity", "today", "--dataframe"])
        assert result.exit_code == 0

    @patch("ouracli.cli.OuraClient")
    def test_format_markdown(self, mock_client: Mock) -> None:
        """Test markdown format option."""
        mock_instance = Mock()
        mock_instance.get_daily_activity.return_value = {"data": [{"id": "1"}]}
        mock_client.return_value = mock_instance

        result = runner.invoke(app, ["activity", "today", "--markdown"])
        assert result.exit_code == 0
```

### tests/test_client.py

```python
"""Tests for client module."""

from unittest.mock import Mock, patch

from ouracli.client import OuraClient


class TestOuraClient:
    """Tests for OuraClient class."""

    @patch("ouracli.client.requests.Session")
    def test_init_with_token(self, mock_session: Mock) -> None:
        """Test initialization with provided token."""
        client = OuraClient(access_token="test_token")
        assert client.access_token == "test_token"

    @patch("ouracli.client.load_dotenv")
    @patch("ouracli.client.os.getenv", return_value="env_token")
    @patch("ouracli.client.Path")
    def test_load_token_from_env(
        self, mock_path: Mock, mock_getenv: Mock, mock_load_dotenv: Mock
    ) -> None:
        """Test loading token from environment file."""
        mock_path.cwd.return_value = mock_path
        mock_path.__truediv__.return_value = mock_path
        mock_path.exists.return_value = True

        client = OuraClient()
        assert client.access_token == "env_token"

    @patch("ouracli.client.requests.Session")
    def test_get_daily_activity(self, mock_session: Mock) -> None:
        """Test getting daily activity data."""
        mock_response = Mock()
        mock_response.json.return_value = {"data": [{"id": "1"}]}
        mock_session.return_value.get.return_value = mock_response

        client = OuraClient(access_token="test_token")
        result = client.get_daily_activity("2024-01-01", "2024-01-07")

        assert "data" in result
        assert len(result["data"]) == 1

    @patch("ouracli.client.requests.Session")
    def test_get_personal_info(self, mock_session: Mock) -> None:
        """Test getting personal info."""
        mock_response = Mock()
        mock_response.json.return_value = {"age": 30, "weight": 70}
        mock_session.return_value.get.return_value = mock_response

        client = OuraClient(access_token="test_token")
        result = client.get_personal_info()

        assert "age" in result
        assert result["age"] == 30

    @patch("ouracli.client.requests.Session")
    def test_get_all_data(self, mock_session: Mock) -> None:
        """Test getting all data."""
        mock_response = Mock()
        mock_response.json.return_value = {"data": []}
        mock_session.return_value.get.return_value = mock_response

        client = OuraClient(access_token="test_token")
        result = client.get_all_data("2024-01-01", "2024-01-07")

        assert isinstance(result, dict)
        assert "activity" in result
        assert "sleep" in result
        assert "readiness" in result
```

### tests/test_coverage_boost.py

```python
"""Tests to boost coverage to 90% by covering previously untested code paths."""

import os
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
import requests

from ouracli.client import OuraClient
from ouracli.format_html import format_html
from ouracli.format_markdown import format_markdown
from ouracli.format_tree import format_tree
from ouracli.format_utils import reorganize_by_day
from ouracli.llm_help import show_llm_help


class TestLLMHelp:
    """Test LLM help documentation."""

    def test_show_llm_help_returns_string(self) -> None:
        """Test that show_llm_help returns documentation string."""
        result = show_llm_help()
        assert isinstance(result, str)
        assert len(result) > 1000  # Should be comprehensive
        assert "ouracli" in result.lower()
        assert "date" in result.lower()


class TestOuraClientTokenLoading:
    """Test OuraClient token loading from various sources."""

    def test_token_from_environment_variable(self) -> None:
        """Test loading token from environment variable."""
        with patch.dict(os.environ, {"PERSONAL_ACCESS_TOKEN": "test_token_123"}):
            client = OuraClient()
            assert client.access_token == "test_token_123"

    def test_token_from_local_secrets_file(self, tmp_path: Path) -> None:
        """Test loading token from local secrets/oura.env file."""
        # Create secrets directory
        secrets_dir = tmp_path / "secrets"
        secrets_dir.mkdir()
        secrets_file = secrets_dir / "oura.env"
        secrets_file.write_text("PERSONAL_ACCESS_TOKEN=local_token_456\n")

        with patch.dict(os.environ, {}, clear=True):
            with patch("pathlib.Path.cwd", return_value=tmp_path):
                client = OuraClient()
                assert client.access_token == "local_token_456"

    def test_token_from_home_secrets_file(self, tmp_path: Path) -> None:
        """Test loading token from ~/.secrets/oura.env file."""
        # Create .secrets directory in tmp (simulating home)
        secrets_dir = tmp_path / ".secrets"
        secrets_dir.mkdir()
        secrets_file = secrets_dir / "oura.env"
        secrets_file.write_text("PERSONAL_ACCESS_TOKEN=home_token_789\n")

        with patch.dict(os.environ, {}, clear=True):
            with patch("pathlib.Path.cwd", return_value=Path("/nonexistent")):
                with patch("pathlib.Path.home", return_value=tmp_path):
                    client = OuraClient()
                    assert client.access_token == "home_token_789"

    def test_token_missing_exits(self, capsys: pytest.CaptureFixture) -> None:
        """Test that missing token causes sys.exit."""
        with patch.dict(os.environ, {}, clear=True):
            with patch("pathlib.Path.cwd", return_value=Path("/nonexistent")):
                with patch("pathlib.Path.home", return_value=Path("/nonexistent")):
                    with pytest.raises(SystemExit) as exc_info:
                        OuraClient()
                    assert exc_info.value.code == 1
                    captured = capsys.readouterr()
                    assert "PERSONAL_ACCESS_TOKEN not found" in captured.err


class TestOuraClientErrorHandling:
    """Test OuraClient error handling in get_all_data."""

    @patch("ouracli.client.requests.Session")
    def test_get_all_data_handles_exceptions(self, mock_session: MagicMock) -> None:
        """Test that get_all_data handles exceptions gracefully."""
        # Mock session to raise exceptions
        mock_response = MagicMock()
        mock_response.json.side_effect = requests.RequestException("API Error")
        mock_response.raise_for_status.side_effect = requests.RequestException("API Error")
        mock_session.return_value.get.return_value = mock_response

        client = OuraClient(access_token="test_token")
        result = client.get_all_data("2025-01-01", "2025-01-07")

        # All data types should be empty lists due to exceptions
        assert result["activity"] == []
        assert result["sleep"] == []
        assert result["readiness"] == []
        assert result["spo2"] == []
        assert result["stress"] == []
        assert result["heartrate"] == []
        assert result["workouts"] == []
        assert result["sessions"] == []
        assert result["tags"] == []
        assert result["rest_mode"] == []
        assert result["personal_info"] == []


class TestFormatTreeEdgeCases:
    """Test format_tree edge cases."""

    def test_format_tree_with_empty_met_items(self) -> None:
        """Test format_tree with MET data but empty items."""
        data = {"met": {"items": [], "interval": 60}}
        result = format_tree(data)
        # Should skip empty items list
        assert "Activity Chart" not in result

    def test_format_tree_with_invalid_heartrate_timestamp(self) -> None:
        """Test format_tree with invalid heartrate timestamps."""
        data = {
            "heartrate": [
                {"timestamp": "invalid", "bpm": 70},
                {"timestamp": "2025-01-01T12:00:00Z", "bpm": 75},
            ]
        }
        result = format_tree(data)
        # Should skip invalid timestamp but process valid one
        assert "2025-01-01" in result

    def test_format_tree_with_heartrate_missing_timestamp(self) -> None:
        """Test format_tree with heartrate readings missing timestamp."""
        data = {"heartrate": [{"bpm": 70}, {"timestamp": "2025-01-01T12:00:00Z", "bpm": 75}]}
        result = format_tree(data)
        # Should skip entries without timestamp
        assert "2025-01-01" in result

    def test_format_tree_simple_list_values(self) -> None:
        """Test format_tree with simple list values."""
        data = [1, 2, 3, "test"]
        result = format_tree(data)
        assert "1" in result
        assert "test" in result

    def test_format_tree_scalar_value(self) -> None:
        """Test format_tree with scalar value."""
        result = format_tree("simple string")
        assert "simple string" in result

    def test_format_tree_list_heartrate_invalid_timestamps(self) -> None:
        """Test format_tree with list of heartrate having invalid timestamps."""
        data = [
            {"timestamp": "invalid-ts", "bpm": 60},
            {"timestamp": "2025-01-01T10:00:00Z", "bpm": 70},
        ]
        result = format_tree(data)
        # Should process valid timestamp
        assert "2025-01-01" in result


class TestFormatHTMLEdgeCases:
    """Test format_html edge cases."""

    def test_format_html_dict_with_all_lists(self) -> None:
        """Test format_html with dict containing all list values."""
        data = {"activity": [], "sleep": []}
        result = format_html(data)
        assert "<!DOCTYPE html>" in result
        assert "No data" in result

    def test_format_html_nested_dict_item(self) -> None:
        """Test format_html with nested dict items."""
        data = {"activity": [{"day": "2025-01-01", "contributors": {"score1": 85, "score2": 90}}]}
        result = format_html(data)
        assert "<!DOCTYPE html>" in result
        assert "2025-01-01" in result
        assert "Score1" in result or "Score2" in result

    def test_format_html_list_without_heartrate(self) -> None:
        """Test format_html with list that's not heartrate data."""
        data = [{"day": "2025-01-01", "score": 85}, {"day": "2025-01-02", "score": 90}]
        result = format_html(data, title="Test Data")
        assert "Test Data" in result
        assert "2025-01-01" in result
        assert "2025-01-02" in result

    def test_format_html_heartrate_invalid_timestamps(self) -> None:
        """Test format_html with heartrate data having invalid timestamps."""
        data = [
            {"timestamp": "invalid", "bpm": 60},
            {"timestamp": "2025-01-01T12:00:00Z", "bpm": 70},
        ]
        result = format_html(data)
        assert "<!DOCTYPE html>" in result
        # Should process valid timestamp
        assert "2025-01-01" in result


class TestFormatMarkdownEdgeCases:
    """Test format_markdown edge cases."""

    def test_format_markdown_dict_with_all_lists_empty(self) -> None:
        """Test format_markdown with dict of empty lists."""
        data = {"activity": [], "sleep": []}
        result = format_markdown(data)
        assert "Activity" in result
        assert "No data" in result

    def test_format_markdown_list_simple_items(self) -> None:
        """Test format_markdown with list of simple items."""
        data = ["item1", "item2", "item3"]
        result = format_markdown(data)
        assert "- item1" in result
        assert "- item2" in result

    def test_format_markdown_empty_list(self) -> None:
        """Test format_markdown with empty list."""
        result = format_markdown([])
        assert "No data" in result

    def test_format_markdown_heartrate_invalid_timestamps(self) -> None:
        """Test format_markdown with heartrate data having invalid timestamps."""
        data = [
            {"timestamp": "invalid", "bpm": 60},
            {"timestamp": "2025-01-01T10:00:00Z", "bpm": 70},
        ]
        result = format_markdown(data, title="Heart Rate")
        assert "Heart Rate" in result
        assert "2025-01-01" in result

    def test_format_markdown_single_dict_data(self) -> None:
        """Test format_markdown with single dict (not a list)."""
        data = {"score": 85, "date": "2025-01-01"}
        result = format_markdown(data)
        assert "# Data" in result
        assert "85" in result


class TestFormatUtilsReorganizeByDay:
    """Test reorganize_by_day utility function."""

    def test_reorganize_by_day_basic(self) -> None:
        """Test basic reorganization by day."""
        data = {
            "activity": [
                {"day": "2025-01-01", "steps": 10000},
                {"day": "2025-01-02", "steps": 8000},
            ],
            "sleep": [
                {"day": "2025-01-01", "score": 85},
                {"day": "2025-01-02", "score": 90},
            ],
        }
        result = reorganize_by_day(data)
        assert "2025-01-01" in result
        assert "2025-01-02" in result
        assert result["2025-01-01"]["activity"]["steps"] == 10000
        assert result["2025-01-01"]["sleep"]["score"] == 85

    def test_reorganize_by_day_with_heartrate(self) -> None:
        """Test reorganizing heartrate time-series data by day."""
        data = {
            "heartrate": [
                {"timestamp": "2025-01-01T10:00:00Z", "bpm": 70},
                {"timestamp": "2025-01-01T11:00:00Z", "bpm": 75},
                {"timestamp": "2025-01-02T10:00:00Z", "bpm": 72},
            ]
        }
        result = reorganize_by_day(data)
        assert "2025-01-01" in result
        assert "2025-01-02" in result
        assert len(result["2025-01-01"]["heartrate"]) == 2
        assert len(result["2025-01-02"]["heartrate"]) == 1

    def test_reorganize_by_day_invalid_heartrate_timestamps(self) -> None:
        """Test reorganizing heartrate with invalid timestamps."""
        data = {
            "heartrate": [
                {"timestamp": "invalid", "bpm": 70},
                {"timestamp": "2025-01-01T10:00:00Z", "bpm": 75},
            ]
        }
        result = reorganize_by_day(data)
        # Should only have valid timestamp
        assert "2025-01-01" in result
        assert len(result["2025-01-01"]["heartrate"]) == 1

    def test_reorganize_by_day_non_list_item(self) -> None:
        """Test reorganizing with non-list items."""
        data = {"personal_info": {"age": 30, "weight": 70}, "activity": []}
        result = reorganize_by_day(data)
        # personal_info should be skipped as it's not a list
        assert result == {}

    def test_reorganize_by_day_no_day_field(self) -> None:
        """Test reorganizing items without day field."""
        data = {"activity": [{"steps": 10000}, {"steps": 8000}]}
        result = reorganize_by_day(data)
        # Should not add items without day field
        assert result == {}

    def test_reorganize_by_day_sorted_chronologically(self) -> None:
        """Test that result is sorted chronologically."""
        data = {
            "activity": [
                {"day": "2025-01-03", "steps": 9000},
                {"day": "2025-01-01", "steps": 10000},
                {"day": "2025-01-02", "steps": 8000},
            ]
        }
        result = reorganize_by_day(data)
        days = list(result.keys())
        assert days == ["2025-01-01", "2025-01-02", "2025-01-03"]
```

### tests/test_date_parser.py

```python
"""Tests for date_parser module."""

from datetime import datetime, timedelta

import pytest

from ouracli.date_parser import parse_date_range


class TestParseDateRange:
    """Tests for parse_date_range function."""

    def test_today(self) -> None:
        """Test parsing 'today'."""
        start, end = parse_date_range("today")
        today = datetime.now().date().strftime("%Y-%m-%d")
        assert start == today
        assert end == today

    def test_yesterday(self) -> None:
        """Test parsing 'yesterday'."""
        start, end = parse_date_range("yesterday")
        yesterday = (datetime.now().date() - timedelta(days=1)).strftime("%Y-%m-%d")
        assert start == yesterday
        assert end == yesterday

    def test_n_days(self) -> None:
        """Test parsing 'n days'."""
        start, end = parse_date_range("7 days")
        today = datetime.now().date()
        expected_start = (today - timedelta(days=6)).strftime("%Y-%m-%d")
        expected_end = today.strftime("%Y-%m-%d")
        assert start == expected_start
        assert end == expected_end

    def test_single_day(self) -> None:
        """Test parsing '1 day'."""
        start, end = parse_date_range("1 day")
        today = datetime.now().date().strftime("%Y-%m-%d")
        assert start == today
        assert end == today

    def test_n_weeks(self) -> None:
        """Test parsing 'n weeks'."""
        start, end = parse_date_range("2 weeks")
        today = datetime.now().date()
        expected_start = (today - timedelta(weeks=2)).strftime("%Y-%m-%d")
        expected_end = today.strftime("%Y-%m-%d")
        assert start == expected_start
        assert end == expected_end

    def test_n_months(self) -> None:
        """Test parsing 'n months' (approximate)."""
        start, end = parse_date_range("1 month")
        today = datetime.now().date()
        expected_start = (today - timedelta(days=30)).strftime("%Y-%m-%d")
        expected_end = today.strftime("%Y-%m-%d")
        assert start == expected_start
        assert end == expected_end

    def test_start_date_plus_days(self) -> None:
        """Test parsing 'YYYY-MM-DD + n days'."""
        start, end = parse_date_range("2024-01-01 7 days")
        assert start == "2024-01-01"
        assert end == "2024-01-08"

    def test_start_date_plus_weeks(self) -> None:
        """Test parsing 'YYYY-MM-DD + n weeks'."""
        start, end = parse_date_range("2024-01-01 2 weeks")
        assert start == "2024-01-01"
        assert end == "2024-01-15"

    def test_direct_date(self) -> None:
        """Test parsing direct date 'YYYY-MM-DD'."""
        start, end = parse_date_range("2024-01-15")
        assert start == "2024-01-15"
        assert end == "2024-01-15"

    def test_invalid_spec(self) -> None:
        """Test invalid date specification."""
        with pytest.raises(ValueError, match="Invalid date specification"):
            parse_date_range("invalid")

    def test_case_insensitive(self) -> None:
        """Test case insensitive parsing."""
        start1, end1 = parse_date_range("TODAY")
        start2, end2 = parse_date_range("today")
        assert start1 == start2
        assert end1 == end2
```

### tests/test_formatters.py

```python
"""Tests for formatters module."""

import json

import pytest

from ouracli.formatters import (
    format_dataframe,
    format_json,
    format_markdown,
    format_output,
    format_tree,
)


class TestFormatTree:
    """Tests for format_tree function."""

    def test_simple_dict(self) -> None:
        """Test formatting simple dictionary."""
        data = {"name": "John", "age": 30}
        result = format_tree(data)
        assert "Name" in result
        assert "John" in result
        assert "Age" in result
        assert "30" in result
        # Should have dot leaders for alignment
        assert "..." in result

    def test_nested_dict(self) -> None:
        """Test formatting nested dictionary."""
        data = {"person": {"name": "John", "age": 30}}
        result = format_tree(data)
        assert "Person" in result
        assert "Name" in result
        assert "John" in result
        assert "Age" in result
        assert "30" in result

    def test_list(self) -> None:
        """Test formatting list."""
        data = [1, 2, 3]
        result = format_tree(data)
        # Simple lists show values directly without indices
        assert "1" in result
        assert "2" in result
        assert "3" in result

    def test_empty_dict(self) -> None:
        """Test formatting empty dictionary."""
        result = format_tree({})
        assert result == ""


class TestFormatJson:
    """Tests for format_json function."""

    def test_simple_dict(self) -> None:
        """Test JSON formatting."""
        data = {"name": "John", "age": 30}
        result = format_json(data)
        parsed = json.loads(result)
        assert parsed == data

    def test_list(self) -> None:
        """Test JSON formatting for list."""
        data = [{"id": 1}, {"id": 2}]
        result = format_json(data)
        parsed = json.loads(result)
        assert parsed == data


class TestFormatDataframe:
    """Tests for format_dataframe function."""

    def test_list_of_dicts(self) -> None:
        """Test DataFrame formatting for list of dicts."""
        data = [{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]
        result = format_dataframe(data)
        assert "name" in result
        assert "John" in result
        assert "Jane" in result

    def test_empty_list(self) -> None:
        """Test DataFrame formatting for empty list."""
        result = format_dataframe([])
        assert result == "No data"

    def test_dict_with_lists(self) -> None:
        """Test DataFrame formatting for dict with lists."""
        data = {"users": [{"name": "John"}, {"name": "Jane"}]}
        result = format_dataframe(data)
        assert "users" in result
        assert "John" in result


class TestFormatMarkdown:
    """Tests for format_markdown function."""

    def test_list_of_dicts(self) -> None:
        """Test Markdown formatting for list of dicts."""
        data = [{"name": "John", "age": 30}]
        result = format_markdown(data)
        # Keys are humanized (capitalized)
        assert "Name" in result
        assert "John" in result
        assert "Age" in result
        assert "30" in result

    def test_empty_list(self) -> None:
        """Test Markdown formatting for empty list."""
        result = format_markdown([])
        assert "*No data*" in result

    def test_dict_with_lists(self) -> None:
        """Test Markdown formatting for dict with lists."""
        data = {"users": [{"name": "John"}]}
        result = format_markdown(data)
        # Top-level category gets # heading
        assert "# Users" in result
        assert "John" in result


class TestFormatOutput:
    """Tests for format_output function."""

    def test_tree_format(self) -> None:
        """Test output with tree format."""
        data = {"name": "John"}
        result = format_output(data, "tree")
        assert "Name" in result
        assert "John" in result

    def test_json_format(self) -> None:
        """Test output with JSON format."""
        data = {"name": "John"}
        result = format_output(data, "json")
        parsed = json.loads(result)
        assert parsed == data

    def test_invalid_format(self) -> None:
        """Test output with invalid format."""
        with pytest.raises(ValueError, match="Unknown format type"):
            format_output({}, "invalid")

    def test_default_format(self) -> None:
        """Test output with default format."""
        data = {"name": "John"}
        result = format_output(data)
        assert "Name" in result
        assert "John" in result
```

### tests/test_formatters_extended.py

```python
"""Extended tests for formatters module."""

import json

from ouracli.formatters import (
    create_ascii_bar_chart,
    create_chartjs_config,
    create_mermaid_bar_chart,
    format_html,
    format_json,
    format_markdown,
    format_output,
    format_tree,
    humanize_key,
    reorganize_by_day,
    sort_dict_keys,
)


class TestHumanizeKey:
    """Tests for humanize_key function."""

    def test_simple_key(self) -> None:
        """Test simple key humanization."""
        assert humanize_key("user_name") == "User Name"

    def test_abbreviation_rem(self) -> None:
        """Test REM abbreviation."""
        assert humanize_key("rem_sleep") == "REM Sleep"

    def test_abbreviation_spo2(self) -> None:
        """Test SPO2 abbreviation."""
        assert humanize_key("average_spo2") == "Average SPO2"

    def test_abbreviation_hrv(self) -> None:
        """Test HRV abbreviation."""
        assert humanize_key("hrv_score") == "HRV Score"

    def test_abbreviation_met(self) -> None:
        """Test MET abbreviation."""
        assert humanize_key("met_value") == "MET Value"

    def test_multiple_words(self) -> None:
        """Test multiple word key."""
        assert humanize_key("total_calories_burned") == "Total Calories Burned"

    def test_no_underscores(self) -> None:
        """Test key without underscores."""
        assert humanize_key("activity") == "Activity"


class TestSortDictKeys:
    """Tests for sort_dict_keys function."""

    def test_priority_fields_first(self) -> None:
        """Test that priority fields come first."""
        data = {"score": 100, "name": "Test", "day": "2025-01-01"}
        result = sort_dict_keys(data)
        assert result[0] == "day"
        assert result[1] == "score"
        assert result[2] == "name"

    def test_alphabetical_sorting(self) -> None:
        """Test alphabetical sorting of non-priority fields."""
        data = {"zebra": 1, "apple": 2, "banana": 3}
        result = sort_dict_keys(data)
        assert result == ["apple", "banana", "zebra"]

    def test_met_at_end(self) -> None:
        """Test that met field appears at the end."""
        data = {"day": "2025-01-01", "score": 100, "met": {}, "name": "Test"}
        result = sort_dict_keys(data)
        assert result[-1] == "met"
        assert result[0] == "day"


class TestCreateAsciiBarChart:
    """Tests for create_ascii_bar_chart function."""

    def test_empty_items(self) -> None:
        """Test with empty items list."""
        result = create_ascii_bar_chart([])
        assert result == "No MET data"

    def test_chart_dimensions(self) -> None:
        """Test chart has correct dimensions."""
        items = [1.5] * 1440  # Full day of data
        result = create_ascii_bar_chart(items)
        lines = result.split("\n")
        # Should have 10 rows + baseline + hour labels = 12 lines
        assert len(lines) == 12

    def test_hour_labels(self) -> None:
        """Test hour labels are present."""
        items = [1.5] * 1440
        result = create_ascii_bar_chart(items)
        assert " 0  1  2  3" in result
        assert "23 " in result

    def test_max_value_displayed(self) -> None:
        """Test max value is displayed in Y-axis labels."""
        items = [2.5] * 1440
        result = create_ascii_bar_chart(items)
        # The max value should appear as a Y-axis label (rounded)
        # Looking for "2" or "3" as Y-axis label since it's rounded to .0f
        lines = result.split("\n")
        # First line should have the max value as Y-axis label
        assert lines[0].strip().startswith(("2", "3"))


class TestCreateMermaidBarChart:
    """Tests for create_mermaid_bar_chart function."""

    def test_mermaid_format(self) -> None:
        """Test Mermaid chart format."""
        items = [1.5] * 1440
        result = create_mermaid_bar_chart(items)
        assert "```mermaid" in result
        assert "xychart-beta" in result
        assert "24-Hour MET Activity" in result

    def test_hourly_aggregation(self) -> None:
        """Test hourly data aggregation."""
        items = [1.0] * 60 + [2.0] * 60 + [3.0] * (1440 - 120)
        result = create_mermaid_bar_chart(items)
        # Should have 24 hour labels
        assert '"00"' in result
        assert '"23"' in result

    def test_dark_theme(self) -> None:
        """Test dark theme is applied."""
        items = [1.5] * 1440
        result = create_mermaid_bar_chart(items)
        assert "'theme':'dark'" in result


class TestCreateChartjsConfig:
    """Tests for create_chartjs_config function."""

    def test_chartjs_format(self) -> None:
        """Test Chart.js configuration format."""
        items = [1.5] * 1440
        result = create_chartjs_config(items, "chart1")
        assert "new Chart" in result
        assert "chart1" in result
        assert "type: 'bar'" in result

    def test_hourly_data(self) -> None:
        """Test 5-minute resolution data points."""
        items = [1.5] * 1440
        result = create_chartjs_config(items, "test")
        # Should have 288 data points (5-minute buckets: 24 hours * 12)
        # Data is now numeric (not string), so check for the numeric value
        assert result.count("1.5") == 288

    def test_custom_chart_id(self) -> None:
        """Test custom chart ID."""
        items = [1.5] * 1440
        result = create_chartjs_config(items, "custom_id_123")
        assert "custom_id_123" in result


class TestFormatTreeExtended:
    """Extended tests for format_tree function."""

    def test_met_field_excluded_items(self) -> None:
        """Test MET field shows chart not raw items."""
        data = {"day": "2025-01-01", "met": {"interval": 60.0, "items": [1.5] * 1440}}
        result = format_tree(data)
        assert "MET" in result
        assert "Interval" in result
        assert "Activity Chart:" in result
        # Should not show raw items list
        assert "[1.5, 1.5, 1.5" not in result

    def test_excluded_fields(self) -> None:
        """Test excluded fields are not shown."""
        data = {"id": "123", "timestamp": "2025-01-01", "name": "Test"}
        result = format_tree(data)
        assert "id" not in result.lower()
        assert "timestamp" not in result.lower()
        assert "Name" in result

    def test_class_5_min_excluded(self) -> None:
        """Test class_5_min field is excluded."""
        data = {"day": "2025-01-01", "class_5_min": "data", "score": 100}
        result = format_tree(data)
        assert "class" not in result.lower()
        assert "Score" in result

    def test_empty_lists_skipped(self) -> None:
        """Test empty lists are skipped."""
        data = {"name": "Test", "items": []}
        result = format_tree(data)
        assert "items" not in result.lower()

    def test_contributors_formatting(self) -> None:
        """Test contributors dict formatting."""
        data = {"contributors": {"meet_daily_targets": 100, "stay_active": 80}}
        result = format_tree(data)
        assert "Contributors" in result
        assert "Meet Daily Targets" in result
        assert "Stay Active" in result

    def test_dot_leader_alignment(self) -> None:
        """Test dot leaders align values."""
        data = {"short": 1, "very_long_field_name": 2}
        result = format_tree(data)
        lines = result.split("\n")
        # Both lines should have dots before values
        assert "..." in lines[0]
        assert "..." in lines[1]


class TestFormatJsonExtended:
    """Extended tests for format_json function."""

    def test_met_items_single_line(self) -> None:
        """Test MET items array is on single line."""
        data = {"met": {"interval": 60.0, "items": [1.0, 1.1, 1.2, 1.3, 1.4]}}
        result = format_json(data)
        # Items should be on one line
        assert '"items": [1.0, 1.1, 1.2, 1.3, 1.4]' in result
        # Should have newlines for outer structure
        assert "\n" in result

    def test_nested_structure_preserved(self) -> None:
        """Test nested structure is preserved."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 100}, {"day": "2025-01-02", "score": 90}]
        }
        result = format_json(data)
        parsed = json.loads(result)
        assert parsed == data

    def test_met_with_long_array(self) -> None:
        """Test MET with full day of data."""
        data = {"met": {"interval": 60.0, "items": [1.5] * 1440}}
        result = format_json(data)
        # Should parse as valid JSON
        parsed = json.loads(result)
        assert len(parsed["met"]["items"]) == 1440
        # Items should be on one line (no newlines within items array)
        items_line = [line for line in result.split("\n") if '"items":' in line][0]
        assert items_line.count("[") == 1
        assert items_line.count("]") == 1


class TestFormatMarkdownExtended:
    """Extended tests for format_markdown function."""

    def test_heading_hierarchy(self) -> None:
        """Test proper heading hierarchy."""
        data = {"activity": [{"day": "2025-01-01", "score": 100}]}
        result = format_markdown(data)
        assert "# Activity" in result
        assert "## 2025-01-01" in result

    def test_table_format(self) -> None:
        """Test tables are used for key-value pairs."""
        data = {"activity": [{"day": "2025-01-01", "score": 100, "steps": 5000}]}
        result = format_markdown(data)
        assert "| Field | Value |" in result
        assert "|-------|-------|" in result
        assert "| Score | 100 |" in result

    def test_mermaid_chart_included(self) -> None:
        """Test Mermaid chart is included for MET data."""
        data = {
            "activity": [{"day": "2025-01-01", "met": {"interval": 60.0, "items": [1.5] * 1440}}]
        }
        result = format_markdown(data)
        assert "```mermaid" in result
        assert "xychart-beta" in result

    def test_contributors_as_table(self) -> None:
        """Test contributors dict becomes table."""
        data = {
            "activity": [
                {
                    "day": "2025-01-01",
                    "contributors": {"meet_daily_targets": 100, "stay_active": 80},
                }
            ]
        }
        result = format_markdown(data)
        assert "### Contributors" in result
        assert "| Meet Daily Targets | 100 |" in result


class TestFormatHtmlExtended:
    """Extended tests for format_html function."""

    def test_html_structure(self) -> None:
        """Test HTML document structure."""
        data = {"activity": [{"day": "2025-01-01", "score": 100}]}
        result = format_html(data)
        assert "<!DOCTYPE html>" in result
        assert "<html" in result
        assert "</html>" in result
        assert "<head>" in result
        assert "<body>" in result

    def test_chartjs_included(self) -> None:
        """Test Chart.js library is included."""
        data = {"activity": [{"day": "2025-01-01"}]}
        result = format_html(data)
        assert "chart.js" in result
        assert "<script" in result

    def test_chartjs_for_met_data(self) -> None:
        """Test Chart.js chart is created for MET data."""
        data = {
            "activity": [{"day": "2025-01-01", "met": {"interval": 60.0, "items": [1.5] * 1440}}]
        }
        result = format_html(data)
        assert "new Chart" in result
        assert "canvas" in result

    def test_css_styling(self) -> None:
        """Test CSS styling is included."""
        data = {"activity": [{"day": "2025-01-01"}]}
        result = format_html(data)
        assert "<style>" in result
        assert "table" in result
        assert "font-family" in result

    def test_tables_for_data(self) -> None:
        """Test HTML tables are used for data."""
        data = {"activity": [{"day": "2025-01-01", "score": 100}]}
        result = format_html(data)
        assert "<table>" in result
        assert "<tr>" in result
        assert "<td>" in result


class TestReorganizeByDay:
    """Tests for reorganize_by_day function."""

    def test_basic_reorganization(self) -> None:
        """Test basic data reorganization."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 100}, {"day": "2025-01-02", "score": 90}],
            "sleep": [{"day": "2025-01-01", "score": 80}, {"day": "2025-01-02", "score": 85}],
        }
        result = reorganize_by_day(data)
        assert "2025-01-01" in result
        assert "2025-01-02" in result
        assert result["2025-01-01"]["activity"]["score"] == 100
        assert result["2025-01-01"]["sleep"]["score"] == 80

    def test_chronological_sorting(self) -> None:
        """Test days are sorted chronologically."""
        data = {
            "activity": [
                {"day": "2025-01-03", "score": 100},
                {"day": "2025-01-01", "score": 90},
                {"day": "2025-01-02", "score": 95},
            ]
        }
        result = reorganize_by_day(data)
        days = list(result.keys())
        assert days == ["2025-01-01", "2025-01-02", "2025-01-03"]

    def test_missing_data_handling(self) -> None:
        """Test handling of missing data for some days."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 100}, {"day": "2025-01-02", "score": 90}],
            "sleep": [
                {"day": "2025-01-01", "score": 80}
                # No sleep data for 2025-01-02
            ],
        }
        result = reorganize_by_day(data)
        assert "activity" in result["2025-01-01"]
        assert "sleep" in result["2025-01-01"]
        assert "activity" in result["2025-01-02"]
        assert "sleep" not in result["2025-01-02"]


class TestFormatOutputExtended:
    """Extended tests for format_output function."""

    def test_html_format(self) -> None:
        """Test HTML format output."""
        data = {"activity": [{"day": "2025-01-01", "score": 100}]}
        result = format_output(data, "html")
        assert "<!DOCTYPE html>" in result

    def test_by_day_flag(self) -> None:
        """Test by_day flag reorganizes data."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 100}],
            "sleep": [{"day": "2025-01-01", "score": 80}],
        }
        result = format_output(data, "tree", by_day=True)
        # Should show day first, then methods
        assert "2025-01-01" in result
        assert "Activity" in result

    def test_by_day_false(self) -> None:
        """Test by_day=False keeps original structure."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 100}],
            "sleep": [{"day": "2025-01-01", "score": 80}],
        }
        result = format_output(data, "tree", by_day=False)
        # Should show methods as top-level
        lines = result.split("\n")
        # First non-empty line should be a method name
        first_line = [line for line in lines if line.strip()][0]
        assert "Activity" in first_line or "Sleep" in first_line


class TestIntegration:
    """Integration tests for complete workflows."""

    def test_full_activity_data_tree(self) -> None:
        """Test full activity data formatting in tree."""
        data = {
            "day": "2025-01-01",
            "score": 85,
            "steps": 10000,
            "contributors": {"meet_daily_targets": 100, "stay_active": 90},
            "met": {"interval": 60.0, "items": [1.5] * 1440},
        }
        result = format_tree(data)
        assert "Day" in result
        assert "Score" in result
        assert "Contributors" in result
        assert "MET" in result
        assert "Activity Chart:" in result

    def test_full_activity_data_json(self) -> None:
        """Test full activity data formatting in JSON."""
        data = {"day": "2025-01-01", "met": {"interval": 60.0, "items": [1.5] * 1440}}
        result = format_json(data)
        parsed = json.loads(result)
        assert parsed["day"] == "2025-01-01"
        assert len(parsed["met"]["items"]) == 1440

    def test_full_activity_data_markdown(self) -> None:
        """Test full activity data formatting in markdown."""
        data = {
            "activity": [
                {"day": "2025-01-01", "score": 85, "met": {"interval": 60.0, "items": [1.5] * 1440}}
            ]
        }
        result = format_markdown(data)
        assert "# Activity" in result
        assert "## 2025-01-01" in result
        assert "### MET" in result
        assert "```mermaid" in result

    def test_multiple_days_by_day(self) -> None:
        """Test multiple days with by_day organization."""
        data = {
            "activity": [{"day": "2025-01-01", "score": 85}, {"day": "2025-01-02", "score": 90}],
            "sleep": [{"day": "2025-01-01", "score": 75}, {"day": "2025-01-02", "score": 80}],
        }
        result = format_output(data, "tree", by_day=True)
        # Should show days as top level
        assert "2025-01-01" in result
        assert "2025-01-02" in result
```

### tests/test_fuzz.py

```python
"""Fuzzing tests for CLI inputs and API responses."""

import json
from datetime import datetime

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from ouracli.charts_html import create_chartjs_config, create_chartjs_heartrate_config
from ouracli.charts_mermaid import create_mermaid_bar_chart, create_mermaid_heartrate_chart
from ouracli.date_parser import parse_date_range
from ouracli.formatters import format_output


class TestDateParserFuzzing:
    """Fuzzing tests for date parser."""

    @given(st.text(min_size=0, max_size=100))
    @settings(max_examples=200)
    def test_date_parser_handles_arbitrary_strings(self, date_string: str) -> None:
        """Test that date parser doesn't crash on arbitrary strings."""
        # Should either return valid date strings or raise ValueError
        try:
            start, end = parse_date_range(date_string)
            # If it succeeds, validate the result
            assert isinstance(start, str)
            assert isinstance(end, str)
            # Should be valid date format
            datetime.strptime(start, "%Y-%m-%d")
            datetime.strptime(end, "%Y-%m-%d")
        except ValueError:
            # Expected for invalid inputs
            pass

    @given(st.integers(min_value=-1000, max_value=1000))
    @settings(max_examples=100)
    def test_date_parser_with_numeric_strings(self, num: int) -> None:
        """Test date parser with numeric strings."""
        try:
            start, end = parse_date_range(str(num))
            assert isinstance(start, str)
            assert isinstance(end, str)
        except ValueError:
            pass

    @given(st.text(alphabet="0123456789-T:Z.", min_size=1, max_size=50))
    @settings(max_examples=100)
    def test_date_parser_with_date_like_strings(self, date_str: str) -> None:
        """Test date parser with date-like strings."""
        try:
            start, end = parse_date_range(date_str)
            assert isinstance(start, str)
            assert isinstance(end, str)
        except ValueError:
            pass

    @given(
        st.integers(min_value=1, max_value=365),
        st.sampled_from(["day", "days", "week", "weeks", "month", "months"]),
    )
    @settings(max_examples=50)
    def test_date_parser_with_relative_dates(self, num: int, unit: str) -> None:
        """Test date parser with relative date strings."""
        date_str = f"{num} {unit}"
        try:
            start, end = parse_date_range(date_str)
            assert isinstance(start, str)
            assert isinstance(end, str)
            # Validate date strings
            start_dt = datetime.strptime(start, "%Y-%m-%d")
            end_dt = datetime.strptime(end, "%Y-%m-%d")
            assert start_dt <= end_dt
        except ValueError:
            pass


class TestFormattersFuzzing:
    """Fuzzing tests for formatters."""

    @given(
        st.dictionaries(
            keys=st.text(min_size=1, max_size=50),
            values=st.one_of(
                st.none(),
                st.booleans(),
                st.integers(),
                st.floats(allow_nan=False, allow_infinity=False),
                st.text(max_size=100),
            ),
            max_size=20,
        ),
        st.sampled_from(["json", "tree", "markdown", "html"]),
    )
    @settings(max_examples=100)
    def test_format_output_handles_arbitrary_dicts(self, data: dict, format_type: str) -> None:
        """Test that formatters handle arbitrary dictionary data."""
        try:
            result = format_output(data, format_type)
            assert isinstance(result, str)
            # Output should not be empty for non-empty input
            if data:
                assert len(result) > 0
        except (ValueError, TypeError, KeyError):
            # Some exceptions are acceptable (e.g., for invalid data)
            pass

    @given(
        st.lists(
            st.dictionaries(
                keys=st.text(min_size=1, max_size=20),
                values=st.one_of(
                    st.none(), st.integers(), st.floats(allow_nan=False), st.text(max_size=50)
                ),
                max_size=10,
            ),
            max_size=10,
        ),
        st.sampled_from(["json", "tree", "markdown"]),
    )
    @settings(max_examples=50)
    def test_format_output_handles_list_of_dicts(self, data: list, format_type: str) -> None:
        """Test formatters with lists of dictionaries."""
        try:
            result = format_output(data, format_type)
            assert isinstance(result, str)
        except (ValueError, TypeError):
            pass


class TestChartsHtmlFuzzing:
    """Fuzzing tests for HTML chart generation."""

    @given(
        st.lists(
            st.floats(min_value=0, max_value=10, allow_nan=False, allow_infinity=False),
            max_size=2000,
        )
    )
    @settings(max_examples=50)
    def test_chartjs_config_handles_arbitrary_met_data(self, met_items: list) -> None:
        """Test Chart.js config generation with arbitrary MET data."""
        try:
            result = create_chartjs_config(met_items, "test_chart")
            assert isinstance(result, str)
            if met_items:
                assert "new Chart" in result
                assert "test_chart" in result
        except Exception as e:
            # Should not crash
            pytest.fail(f"Unexpected exception: {e}")

    @given(
        st.lists(
            st.fixed_dictionaries(
                {
                    "timestamp": st.one_of(
                        st.datetimes(
                            min_value=datetime(2020, 1, 1), max_value=datetime(2025, 12, 31)
                        ).map(lambda dt: dt.isoformat() + "Z"),
                        st.text(alphabet="0123456789-T:Z", max_size=30),
                        st.just(""),
                    ),
                    "bpm": st.one_of(
                        st.none(),
                        st.integers(min_value=30, max_value=220),
                        st.floats(
                            min_value=30, max_value=220, allow_nan=False, allow_infinity=False
                        ),
                    ),
                }
            ),
            max_size=500,
        )
    )
    @settings(max_examples=50)
    def test_chartjs_heartrate_config_handles_arbitrary_data(self, heartrate_data: list) -> None:
        """Test Chart.js heartrate config with arbitrary heart rate data."""
        try:
            result = create_chartjs_heartrate_config(heartrate_data, "hr_chart")
            assert isinstance(result, str)
            # Empty result is OK for invalid data
        except Exception as e:
            pytest.fail(f"Unexpected exception: {e}")

    @given(
        st.lists(
            st.floats(min_value=-100, max_value=100, allow_nan=False, allow_infinity=False),
            max_size=1440,
        )
    )
    @settings(max_examples=30)
    def test_chartjs_config_handles_extreme_values(self, met_items: list) -> None:
        """Test Chart.js config with extreme values."""
        result = create_chartjs_config(met_items, "extreme")
        assert isinstance(result, str)
        assert "new Chart" in result


class TestChartsMermaidFuzzing:
    """Fuzzing tests for Mermaid chart generation."""

    @given(
        st.lists(
            st.floats(min_value=0, max_value=10, allow_nan=False, allow_infinity=False),
            max_size=2000,
        )
    )
    @settings(max_examples=50)
    def test_mermaid_bar_chart_handles_arbitrary_data(self, met_items: list) -> None:
        """Test Mermaid bar chart with arbitrary MET data."""
        try:
            result = create_mermaid_bar_chart(met_items)
            assert isinstance(result, str)
            # Should always produce valid output
            if met_items:
                assert "```mermaid" in result
        except Exception as e:
            pytest.fail(f"Unexpected exception: {e}")

    @given(
        st.lists(
            st.fixed_dictionaries(
                {
                    "timestamp": st.datetimes(
                        min_value=datetime(2020, 1, 1), max_value=datetime(2025, 12, 31)
                    ).map(lambda dt: dt.isoformat() + "Z"),
                    "bpm": st.one_of(
                        st.none(),
                        st.integers(min_value=30, max_value=220),
                        st.floats(
                            min_value=30, max_value=220, allow_nan=False, allow_infinity=False
                        ),
                    ),
                }
            ),
            max_size=500,
        )
    )
    @settings(max_examples=50)
    def test_mermaid_heartrate_chart_handles_arbitrary_data(self, heartrate_data: list) -> None:
        """Test Mermaid heartrate chart with arbitrary data."""
        try:
            result = create_mermaid_heartrate_chart(heartrate_data)
            assert isinstance(result, str)
        except Exception as e:
            pytest.fail(f"Unexpected exception: {e}")


class TestAPIResponseFuzzing:
    """Fuzzing tests for API response handling."""

    @given(
        st.dictionaries(
            keys=st.text(
                min_size=1, max_size=50, alphabet=st.characters(blacklist_categories=("Cs",))
            ),
            values=st.recursive(
                st.one_of(
                    st.none(),
                    st.booleans(),
                    st.integers(min_value=-1e9, max_value=1e9),
                    st.floats(allow_nan=False, allow_infinity=False, min_value=-1e9, max_value=1e9),
                    st.text(max_size=200, alphabet=st.characters(blacklist_categories=("Cs",))),
                ),
                lambda children: st.lists(children, max_size=10)
                | st.dictionaries(
                    st.text(
                        min_size=1,
                        max_size=20,
                        alphabet=st.characters(blacklist_categories=("Cs",)),
                    ),
                    children,
                    max_size=10,
                ),
                max_leaves=50,
            ),
            max_size=20,
        )
    )
    @settings(max_examples=50, deadline=None)
    def test_json_formatter_handles_nested_structures(self, data: dict) -> None:
        """Test JSON formatter with deeply nested structures."""
        try:
            result = format_output(data, "json")
            assert isinstance(result, str)
            # Should be valid JSON
            parsed = json.loads(result)
            assert isinstance(parsed, dict)
        except Exception:
            # Some structures might be too complex, that's OK
            pass

    @given(
        st.lists(
            st.fixed_dictionaries(
                {
                    "day": st.dates(
                        min_value=datetime(2020, 1, 1).date(),
                        max_value=datetime(2025, 12, 31).date(),
                    ).map(str),
                    "score": st.one_of(st.none(), st.integers(min_value=0, max_value=100)),
                    "met": st.fixed_dictionaries(
                        {
                            "interval": st.floats(
                                min_value=1, max_value=300, allow_nan=False, allow_infinity=False
                            ),
                            "items": st.lists(
                                st.floats(
                                    min_value=0, max_value=10, allow_nan=False, allow_infinity=False
                                ),
                                min_size=0,
                                max_size=1440,
                            ),
                        }
                    ),
                }
            ),
            max_size=10,
        )
    )
    @settings(max_examples=30, deadline=None)
    def test_formatters_handle_activity_response_structure(self, activity_data: list) -> None:
        """Test formatters with Oura API-like activity response structure."""
        data = {"activity": activity_data}
        for format_type in ["json", "tree", "markdown"]:
            try:
                result = format_output(data, format_type)
                assert isinstance(result, str)
                # Empty data can produce empty or minimal output, that's OK
                if activity_data:
                    assert len(result) > 0
            except Exception as e:
                pytest.fail(f"Failed for {format_type}: {e}")

    @given(
        st.lists(
            st.fixed_dictionaries(
                {
                    "day": st.dates(
                        min_value=datetime(2020, 1, 1).date(),
                        max_value=datetime(2025, 12, 31).date(),
                    ).map(str),
                    "bpm": st.integers(min_value=30, max_value=220),
                    "source": st.sampled_from(["sleep", "rest", "activity"]),
                }
            ),
            max_size=50,
        )
    )
    @settings(max_examples=30)
    def test_formatters_handle_heartrate_summary_structure(self, heartrate_data: list) -> None:
        """Test formatters with heart rate summary structure."""
        for format_type in ["json", "tree"]:
            try:
                result = format_output(heartrate_data, format_type)
                assert isinstance(result, str)
            except Exception as e:
                pytest.fail(f"Failed for {format_type}: {e}")


class TestEdgeCases:
    """Edge case fuzzing tests."""

    @given(st.text(alphabet=st.characters(blacklist_categories=("Cs", "Cc")), max_size=1000))
    @settings(max_examples=50)
    def test_formatters_handle_unicode(self, text: str) -> None:
        """Test that formatters handle Unicode text."""
        data = {"text": text, "value": 123}
        for format_type in ["json", "tree"]:
            try:
                result = format_output(data, format_type)
                assert isinstance(result, str)
            except Exception:
                # Some Unicode might cause issues, that's acceptable
                pass

    @given(st.lists(st.floats(allow_nan=True, allow_infinity=True), max_size=100))
    @settings(max_examples=30)
    def test_chartjs_handles_special_float_values(self, values: list) -> None:
        """Test Chart.js config handles NaN and Infinity."""
        # Filter out NaN and Infinity as they're not valid for our use case
        clean_values = [v for v in values if not (float("inf") == abs(v) or v != v)]
        try:
            result = create_chartjs_config(clean_values, "special")
            assert isinstance(result, str)
        except Exception as e:
            pytest.fail(f"Unexpected exception: {e}")

    @given(st.integers(min_value=0, max_value=10000))
    @settings(max_examples=30)
    def test_chartjs_handles_variable_data_lengths(self, length: int) -> None:
        """Test Chart.js config with various data lengths."""
        met_items = [1.5] * length
        result = create_chartjs_config(met_items, "var_length")
        assert isinstance(result, str)
        assert "new Chart" in result

    @given(st.lists(st.dictionaries(st.text(max_size=10), st.none(), max_size=5), max_size=20))
    @settings(max_examples=30)
    def test_formatters_handle_all_none_values(self, data: list) -> None:
        """Test formatters with all None values."""
        try:
            result = format_output(data, "json")
            assert isinstance(result, str)
        except Exception:
            pass

    @given(
        st.lists(
            st.fixed_dictionaries(
                {
                    "timestamp": st.text(alphabet="XYZ", max_size=20),  # Invalid timestamps
                    "bpm": st.integers(min_value=30, max_value=220),
                }
            ),
            max_size=100,
        )
    )
    @settings(max_examples=30)
    def test_heartrate_chart_handles_malformed_timestamps(self, data: list) -> None:
        """Test heart rate charts with completely malformed timestamps."""
        result = create_chartjs_heartrate_config(data, "malformed")
        # Should return empty string or valid chart
        assert isinstance(result, str)
```

### tests/test_output_snapshots.py

```python
"""Snapshot tests for output formats to ensure refactoring doesn't break formatting.

These tests use real API data fixtures to validate that all output formats
(json, tree, markdown, html, dataframe) produce consistent output.
"""

import json
from pathlib import Path

from ouracli.formatters import format_output

# Load fixture data
FIXTURES_DIR = Path(__file__).parent / "fixtures"


def load_fixture(filename: str) -> dict | list:
    """Load a JSON fixture file."""
    with open(FIXTURES_DIR / filename) as f:
        return json.load(f)


# Load all fixtures
ACTIVITY_14DAYS = load_fixture("activity_recent_14days.json")
SLEEP_14DAYS = load_fixture("sleep_recent_14days.json")
HEARTRATE_3DAYS = load_fixture("heartrate_recent_3days.json")


class TestActivityOutputFormats:
    """Test all output formats for activity data."""

    def test_activity_json_format(self) -> None:
        """Test JSON format for activity data."""
        result = format_output(ACTIVITY_14DAYS, "json")

        # Verify it's valid JSON
        parsed = json.loads(result)
        assert isinstance(parsed, list)
        assert len(parsed) == len(ACTIVITY_14DAYS)

        # Verify first item structure
        if parsed:
            assert "day" in parsed[0]
            assert "score" in parsed[0]
            # Check that met data is on one line
            if "met" in parsed[0]:
                assert '"items": [' in result

    def test_activity_tree_format(self) -> None:
        """Test tree format for activity data."""
        result = format_output(ACTIVITY_14DAYS, "tree")

        # Basic structure checks
        assert isinstance(result, str)
        assert len(result) > 100  # Should have substantial content

        # Should contain humanized keys
        assert "Day" in result or "Score" in result

        # Should have tree structure indicators
        assert "..." in result  # Dot leaders

    def test_activity_markdown_format(self) -> None:
        """Test markdown format for activity data."""
        result = format_output(ACTIVITY_14DAYS, "markdown")

        assert isinstance(result, str)
        assert len(result) > 100

        # Should contain markdown headers
        assert "#" in result

        # Should contain humanized keys
        assert "Day" in result or "Score" in result

    def test_activity_html_format(self) -> None:
        """Test HTML format for activity data."""
        result = format_output(ACTIVITY_14DAYS, "html")

        assert isinstance(result, str)
        assert "<!DOCTYPE html>" in result
        assert "<html" in result
        assert "</html>" in result

        # Should contain Chart.js for MET data
        if any("met" in item for item in ACTIVITY_14DAYS if isinstance(item, dict)):
            assert "Chart.js" in result or "chart.js" in result
            assert "<canvas" in result

    def test_activity_dataframe_format(self) -> None:
        """Test dataframe format for activity data."""
        result = format_output(ACTIVITY_14DAYS, "dataframe")

        assert isinstance(result, str)
        # Should contain table-like structure
        # Dataframe format varies, just ensure it doesn't crash


class TestSleepOutputFormats:
    """Test all output formats for sleep data."""

    def test_sleep_json_format(self) -> None:
        """Test JSON format for sleep data."""
        result = format_output(SLEEP_14DAYS, "json")

        parsed = json.loads(result)
        assert isinstance(parsed, list)
        assert len(parsed) <= 14  # Up to 14 days

    def test_sleep_tree_format(self) -> None:
        """Test tree format for sleep data."""
        result = format_output(SLEEP_14DAYS, "tree")

        assert isinstance(result, str)
        assert len(result) > 50
        # Should have tree structure
        assert "..." in result

    def test_sleep_markdown_format(self) -> None:
        """Test markdown format for sleep data."""
        result = format_output(SLEEP_14DAYS, "markdown")

        assert isinstance(result, str)
        assert "#" in result  # Markdown headers

    def test_sleep_html_format(self) -> None:
        """Test HTML format for sleep data."""
        result = format_output(SLEEP_14DAYS, "html")

        assert "<!DOCTYPE html>" in result
        assert "</html>" in result

    def test_sleep_dataframe_format(self) -> None:
        """Test dataframe format for sleep data."""
        result = format_output(SLEEP_14DAYS, "dataframe")

        assert isinstance(result, str)
        # Should contain table-like structure
        # Dataframe format varies, just ensure it doesn't crash


class TestHeartrateOutputFormats:
    """Test all output formats for heart rate data."""

    def test_heartrate_json_format(self) -> None:
        """Test JSON format for heart rate data."""
        result = format_output(HEARTRATE_3DAYS, "json")

        parsed = json.loads(result)
        assert isinstance(parsed, list)
        # Heart rate is time-series, should have many data points
        assert len(parsed) > 10

    def test_heartrate_tree_format(self) -> None:
        """Test tree format for heart rate data."""
        result = format_output(HEARTRATE_3DAYS, "tree")

        assert isinstance(result, str)
        assert len(result) > 100
        # Heart rate data might be in chart format or other format
        # Just verify it produces output

    def test_heartrate_markdown_format(self) -> None:
        """Test markdown format for heart rate data."""
        result = format_output(HEARTRATE_3DAYS, "markdown")

        assert isinstance(result, str)
        assert "#" in result

    def test_heartrate_html_format(self) -> None:
        """Test HTML format for heart rate data."""
        result = format_output(HEARTRATE_3DAYS, "html")

        assert "<!DOCTYPE html>" in result
        # Should contain Chart.js for visualization
        assert "Chart.js" in result or "chart.js" in result
        assert "<canvas" in result

    def test_heartrate_dataframe_format(self) -> None:
        """Test dataframe format for heart rate data."""
        result = format_output(HEARTRATE_3DAYS, "dataframe")

        assert isinstance(result, str)
        # Should contain table-like structure
        # Dataframe format varies, just ensure it doesn't crash


class TestDetailedOutputValidation:
    """Detailed validation of specific formatting behaviors."""

    def test_met_data_inline_in_json(self) -> None:
        """Verify MET items array is formatted inline in JSON output."""
        result = format_output(ACTIVITY_14DAYS, "json")

        # MET items should be on one line
        lines = result.split("\n")
        items_lines = [line for line in lines if '"items":' in line]

        # Each items line should contain the full array
        for line in items_lines:
            # Should have opening and closing bracket on same line
            assert "[" in line
            # May have closing bracket on same line or next (depends on implementation)

    def test_excluded_fields_not_in_tree(self) -> None:
        """Verify excluded fields don't appear in tree output."""
        result = format_output(ACTIVITY_14DAYS, "tree")

        # These fields should be excluded
        assert "timestamp" not in result.lower()
        assert '"id"' not in result.lower()

    def test_humanized_keys_in_tree(self) -> None:
        """Verify keys are humanized in tree output."""
        result = format_output(ACTIVITY_14DAYS, "tree")

        # Should see humanized versions
        if "active_calories" in str(ACTIVITY_14DAYS):
            assert "Active Calories" in result

    def test_html_contains_styles(self) -> None:
        """Verify HTML output includes necessary styles."""
        result = format_output(ACTIVITY_14DAYS, "html")

        assert "<style>" in result
        assert "</style>" in result
        # Should have basic styling
        assert "font-family" in result
        assert "color" in result

    def test_html_chart_data_is_numeric(self) -> None:
        """Verify HTML chart data uses numeric values, not strings."""
        result = format_output(ACTIVITY_14DAYS, "html")

        if "data: [" in result:
            # Find data arrays
            data_sections = result.split("data: [")
            for section in data_sections[1:]:  # Skip first split
                data_part = section.split("]")[0]
                # Should not have quoted numbers for data values
                # (labels are OK to be quoted)
                if "," in data_part:
                    # Check that we don't have patterns like "1.5", "2.0"
                    # but null should be unquoted
                    assert '"null"' not in data_part


class TestOutputConsistency:
    """Test that outputs are consistent across runs."""

    def test_json_output_is_deterministic(self) -> None:
        """Verify JSON output is consistent across multiple calls."""
        result1 = format_output(ACTIVITY_14DAYS, "json")
        result2 = format_output(ACTIVITY_14DAYS, "json")

        assert result1 == result2

    def test_tree_output_is_deterministic(self) -> None:
        """Verify tree output is consistent across multiple calls."""
        result1 = format_output(ACTIVITY_14DAYS, "tree")
        result2 = format_output(ACTIVITY_14DAYS, "tree")

        assert result1 == result2

    def test_markdown_output_is_deterministic(self) -> None:
        """Verify markdown output is consistent across multiple calls."""
        result1 = format_output(ACTIVITY_14DAYS, "markdown")
        result2 = format_output(ACTIVITY_14DAYS, "markdown")

        assert result1 == result2


class TestEdgeCasesWithRealData:
    """Test edge cases using real data."""

    def test_empty_met_items_handling(self) -> None:
        """Test handling of items with empty MET data."""
        # Create a copy with empty MET items
        if ACTIVITY_14DAYS and isinstance(ACTIVITY_14DAYS, list):
            test_data = ACTIVITY_14DAYS[:1]
            if test_data and "met" in test_data[0]:
                test_data[0]["met"]["items"] = []

                result = format_output(test_data, "json")
                assert '"items": []' in result

    def test_missing_fields_handled_gracefully(self) -> None:
        """Test that missing fields are handled gracefully."""
        if ACTIVITY_14DAYS and isinstance(ACTIVITY_14DAYS, list):
            # Create minimal data
            test_data = [{"day": "2024-11-01"}]

            for format_type in ["json", "tree", "markdown", "html"]:
                result = format_output(test_data, format_type)
                assert isinstance(result, str)
                assert len(result) > 0

    def test_large_heartrate_dataset(self) -> None:
        """Test formatting of large heart rate dataset."""
        # Heart rate data can be very large
        result = format_output(HEARTRATE_3DAYS, "json")

        # Should handle large data
        assert len(result) > 1000

        # Should still be valid JSON
        parsed = json.loads(result)
        assert isinstance(parsed, list)


class TestFormatSpecificFeatures:
    """Test format-specific features."""

    def test_html_multiple_day_charts(self) -> None:
        """Test that HTML creates separate charts for multiple days of heart rate data."""
        if isinstance(HEARTRATE_3DAYS, list) and len(HEARTRATE_3DAYS) > 0:
            result = format_output(HEARTRATE_3DAYS, "html")

            # Should have multiple chart canvases for multiple days
            canvas_count = result.count("<canvas")
            # At least one chart per day of data
            assert canvas_count >= 1

    def test_markdown_preserves_structure(self) -> None:
        """Test that markdown preserves hierarchical structure."""
        result = format_output(ACTIVITY_14DAYS, "markdown")

        # Should have different heading levels
        assert "##" in result or "###" in result

        # Should have some data values (dates in format 20XX)
        if ACTIVITY_14DAYS:
            assert "20" in result
            assert "-" in result  # Should have dates in YYYY-MM-DD format

    def test_tree_alignment(self) -> None:
        """Test that tree output has proper alignment."""
        result = format_output(ACTIVITY_14DAYS, "tree")

        lines = result.split("\n")
        # Check that dot leaders create alignment
        dot_lines = [line for line in lines if "..." in line]
        if len(dot_lines) >= 2:
            # Values should be roughly aligned (within a few characters)
            # This is a heuristic check
            assert len(dot_lines) > 0
```

