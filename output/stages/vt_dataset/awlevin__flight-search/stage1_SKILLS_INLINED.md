---
name: flight-search
description: Search Google Flights for prices, times, and airlines. No API key required.
homepage: https://github.com/Olafs-World/flight-search
metadata:
  {
    "openclaw":
      {
        "emoji": "✈️",
        "requires": { "bins": ["uvx"] },
        "install":
          [
            {
              "id": "uv",
              "kind": "pip",
              "package": "uv",
              "bins": ["uvx"],
              "label": "Install uv (for uvx)",
            },
          ],
      },
  }
---

# Flight Search

Search Google Flights from the command line. Get prices, times, and airlines - no API key needed.

Built on [fast-flights](https://github.com/AWeirdDev/flights).

## Quick Start

```bash
# one-off search (no install needed)
uvx flight-search DEN LAX --date 2026-03-01

# or install globally
uv tool install flight-search
flight-search JFK LHR --date 2026-06-15 --return 2026-06-22
```

## Options

```
positional arguments:
  origin                Origin airport code (e.g., DEN, LAX, JFK)
  destination           Destination airport code

options:
  --date, -d            Departure date (YYYY-MM-DD) [required]
  --return, -r          Return date for round trips (YYYY-MM-DD)
  --adults, -a          Number of adults (default: 1)
  --children, -c        Number of children (default: 0)
  --class, -C           Seat class: economy, premium-economy, business, first
  --limit, -l           Max results (default: 10)
  --output, -o          Output format: text or json (default: text)
```

## Examples

```bash
# One-way flight
flight-search DEN LAX --date 2026-03-01

# Round trip with passengers
flight-search JFK LHR --date 2026-06-15 --return 2026-06-22 --adults 2

# Business class
flight-search SFO NRT --date 2026-04-01 --class business

# JSON output for parsing
flight-search ORD CDG --date 2026-05-01 --output json
```

## Example Output

```
✈️  DEN → LAX
   One way · 2026-03-01
   Prices are currently: typical

──────────────────────────────────────────────────
   Frontier ⭐ BEST
   🕐 10:43 PM → 12:30 AM +1
   ⏱️  2 hr 47 min
   ✅ Nonstop
   💰 $84

──────────────────────────────────────────────────
   United ⭐ BEST
   🕐 5:33 PM → 7:13 PM
   ⏱️  2 hr 40 min
   ✅ Nonstop
   💰 $139
```

## JSON Output

Returns structured data:

```json
{
  "origin": "DEN",
  "destination": "LAX",
  "date": "2026-03-01",
  "current_price": "typical",
  "flights": [
    {
      "airline": "Frontier",
      "departure_time": "10:43 PM",
      "arrival_time": "12:30 AM",
      "duration": "2 hr 47 min",
      "stops": 0,
      "price": 84,
      "is_best": true
    }
  ]
}
```

## Links

- [PyPI](https://pypi.org/project/flight-search/)
- [GitHub](https://github.com/Olafs-World/flight-search)

## [Additional Markdown]

### AGENTS.md

# AGENTS.md

Instructions for AI agents working on this repository.

## Overview

**flight-search** is a CLI tool for searching Google Flights. Built on [fast-flights](https://github.com/AWeirdDev/flights).

## Development

### Setup

```bash
git clone https://github.com/Olafs-World/flight-search.git
cd flight-search
uv sync
```

### Running Tests

```bash
uv run pytest
uv run ruff check .
```

### Testing Locally

```bash
uv run flight-search DEN LAX --date 2025-03-01
```

## Project Structure

```
flight_search/
├── __init__.py      # Package exports
├── cli.py           # CLI entry point (argparse)
├── search.py        # Core search logic (wraps fast-flights)
tests/
├── test_cli.py      # CLI tests
├── test_search.py   # Search function tests
```

## Making a Release

**⚠️ NEVER manually publish to PyPI!** Always use git tags - CI handles PyPI automatically.

### Release Process

1. **Bump version** in `pyproject.toml`
2. **Update CHANGELOG.md** with changes under new version header
3. **Commit**: `git add -A && git commit -m "Bump version to X.Y.Z"`
4. **Tag**: `git tag vX.Y.Z`
5. **Push both**: `git push && git push --tags`

CI will automatically:
- Run tests on Python 3.9-3.12
- Publish to PyPI (only on tag push)

6. **Create GitHub Release** (optional but recommended):
   - Go to Releases → Draft new release
   - Select the tag you just pushed
   - Copy release notes from CHANGELOG.md

### Why not manual PyPI publish?

- Keeps GitHub releases and PyPI versions in sync
- Ensures tests pass before publishing
- Creates audit trail via CI logs
- Prevents accidental publishes of broken code

## Code Style

- Use `ruff` for linting
- Follow existing patterns in the codebase
- Keep CLI output user-friendly with emoji
- Support both `--output text` and `--output json`

## Dependencies

- `fast-flights` - Google Flights scraper (core dependency)
- `pytest` - Testing (dev)
- `ruff` - Linting (dev)

## Git Conventions

- Commit messages: imperative mood ("Add feature" not "Added feature")
- Co-author AI contributions: `Co-authored-by: olaf-s-app[bot] <259723076+olaf-s-app[bot]@users.noreply.github.com>`

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.7] - 2026-02-06

### Fixed
- Clean error messages instead of dumping raw page garbage
- Validate dates: rejects past dates with clear error
- Suppress noisy output from underlying library

### Changed
- Updated example dates to 2026

## [0.1.6] - 2026-02-06

### Fixed
- Lint errors that prevented 0.1.5 from publishing to PyPI

### Added
- `--upgrade` flag to self-update (auto-detects uv/pipx/pip)

## [0.1.5] - 2026-02-06 (not published)

### Added
- `--upgrade` flag to self-update (auto-detects uv/pipx/pip)

## [0.1.4] - 2026-02-06

### Added
- `--version` / `-v` flag to show version
- README: Added "Updating" section with upgrade commands

## [0.1.3] - 2026-02-06

### Fixed
- Use "common" fetch mode instead of "fallback" (fixes 401 token error)

## [0.1.2] - 2026-02-06

### Changed
- README: Added example output at top
- README: Added troubleshooting section for 401 errors
- README: Removed duplicate example output section

## [0.1.1] - 2026-02-06

### Fixed
- Use absolute URL for banner image on PyPI

## [0.1.0] - 2026-02-06

### Added
- Initial release
- Search Google Flights from the command line
- One-way and round-trip support
- Multiple seat classes (economy, premium-economy, business, first)
- Passenger count options (adults, children)
- Text and JSON output formats
- Built on [fast-flights](https://github.com/AWeirdDev/flights)

### README.md

![flight-search banner](https://raw.githubusercontent.com/Olafs-World/flight-search/main/banner.png)

# ✈️ flight-search

[![PyPI](https://img.shields.io/pypi/v/flight-search)](https://pypi.org/project/flight-search/)
[![Python](https://img.shields.io/pypi/pyversions/flight-search)](https://pypi.org/project/flight-search/)
[![License](https://img.shields.io/pypi/l/flight-search)](https://github.com/Olafs-World/flight-search/blob/main/LICENSE)

CLI tool to search Google Flights. Get prices, times, and airlines from the command line.

```bash
$ flight-search DEN LAX --date 2026-03-01

✈️  DEN → LAX
   One way · 2026-03-01
   Prices are currently: typical

──────────────────────────────────────────────────
   Frontier ⭐ BEST
   🕐 10:43 PM → 12:30 AM +1
   ⏱️  2 hr 47 min
   ✅ Nonstop
   💰 $84

──────────────────────────────────────────────────
   United ⭐ BEST
   🕐 5:33 PM → 7:13 PM
   ⏱️  2 hr 40 min
   ✅ Nonstop
   💰 $139
```

Built on top of [fast-flights](https://github.com/AWeirdDev/flights) - no API key required.

## Installation

```bash
# one-liner
curl -fsSL https://raw.githubusercontent.com/Olafs-World/flight-search/main/install.sh | bash

# using uv (recommended)
uv tool install flight-search

# or pip
pip install flight-search

# or run directly without installing
uvx flight-search DEN LAX --date 2026-03-01
```

## Updating

```bash
# check current version
flight-search --version

# update with uv
uv tool upgrade flight-search

# or with pip
pip install --upgrade flight-search

# or with pipx
pipx upgrade flight-search
```

## Usage

```bash
# One-way flight
flight-search DEN LAX --date 2026-03-01

# Round trip
flight-search JFK LHR --date 2026-06-15 --return 2026-06-22

# Multiple passengers, business class
flight-search SFO NRT --date 2026-04-01 --class business --adults 2

# JSON output for scripts
flight-search ORD CDG --date 2026-05-01 --output json
```

## Options

```
positional arguments:
  origin                Origin airport code (e.g., DEN, LAX, JFK)
  destination           Destination airport code

options:
  --date, -d            Departure date (YYYY-MM-DD) [required]
  --return, -r          Return date for round trips (YYYY-MM-DD)
  --adults, -a          Number of adults (default: 1)
  --children, -c        Number of children (default: 0)
  --class, -C           Seat class: economy, premium-economy, business, first
  --limit, -l           Max results (default: 10)
  --output, -o          Output format: text or json (default: text)
```

## JSON Output

```bash
flight-search DEN LAX --date 2026-03-01 --output json
```

```json
{
  "origin": "DEN",
  "destination": "LAX",
  "date": "2026-03-01",
  "return_date": null,
  "current_price": "typical",
  "flights": [
    {
      "airline": "Frontier",
      "departure_time": "10:43 PM",
      "arrival_time": "12:30 AM",
      "duration": "2 hr 47 min",
      "stops": 0,
      "price": 84,
      "is_best": true
    }
  ]
}
```

## Troubleshooting

### "401 no token provided" error

This can happen when the underlying library's fallback request method fails. Workarounds:

1. **Try again** - Sometimes transient
2. **Use from a different network** - Some networks/regions have issues
3. **Install Playwright** for local browser mode:
   ```bash
   pip install playwright
   playwright install chromium
   ```

The library scrapes Google Flights directly. It doesn't require an API key, but Google's anti-bot measures can sometimes block requests.

## Python API

```python
from flight_search import search_flights

result = search_flights(
    origin="DEN",
    destination="LAX", 
    date="2026-03-01",
    adults=2,
    seat_class="economy",
)

for flight in result.flights:
    print(f"{flight.airline}: ${flight.price}")
```

## Links

- [GitHub](https://github.com/Olafs-World/flight-search)
- [PyPI](https://pypi.org/project/flight-search/)
- [ClawHub Skill](https://clawhub.com/skills/flight-search)
- [fast-flights](https://github.com/AWeirdDev/flights) (underlying library)

## Self-Update

```bash
# Auto-detects how you installed it (uv/pipx/pip) and upgrades
flight-search --upgrade
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "awlevin",
  "slug": "flight-search",
  "displayName": "Flight Search",
  "latest": {
    "version": "0.1.7",
    "publishedAt": 1770362463005,
    "commit": "https://github.com/openclaw/skills/commit/ed6d5626dca96c50f23f4257d5462d30fc04f5d2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770357958746,
      "commit": "https://github.com/openclaw/skills/commit/2afe1494804a18df51bc50957e794c5e81912c30"
    }
  ]
}
```

### flight_search/__init__.py

```python
"""Flight search CLI - Search Google Flights from the command line."""

from .search import search_flights, SearchResult, Flight

__all__ = ["search_flights", "SearchResult", "Flight"]
__version__ = "0.1.7"
```

### flight_search/cli.py

```python
"""CLI for searching Google Flights."""

import argparse
import io
import json
import shutil
import subprocess
import sys
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime
from typing import Optional

from . import __version__
from .search import search_flights, SearchResult


def detect_installer() -> str:
    """Detect how flight-search was installed."""
    shutil.which("flight-search") or sys.executable

    # Check for uv tool installation (typically ~/.local/bin or has uv in path)
    if shutil.which("uv"):
        # Check if uv knows about this tool
        try:
            result = subprocess.run(
                ["uv", "tool", "list"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if "flight-search" in result.stdout:
                return "uv"
        except Exception:
            pass

    # Check for pipx installation
    if shutil.which("pipx"):
        try:
            result = subprocess.run(
                ["pipx", "list"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if "flight-search" in result.stdout:
                return "pipx"
        except Exception:
            pass

    # Default to pip
    return "pip"


def do_upgrade() -> int:
    """Upgrade flight-search using the detected installer."""
    installer = detect_installer()

    print(f"Detected installer: {installer}")
    print(f"Current version: {__version__}")
    print("Upgrading...")

    if installer == "uv":
        cmd = ["uv", "tool", "upgrade", "flight-search"]
    elif installer == "pipx":
        cmd = ["pipx", "upgrade", "flight-search"]
    else:
        cmd = [sys.executable, "-m", "pip", "install", "--upgrade", "flight-search"]

    try:
        subprocess.run(cmd, check=True)
        print("\n✅ Upgrade complete! Run 'flight-search --version' to verify.")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Upgrade failed: {e}", file=sys.stderr)
        return 1


def format_text_output(result: SearchResult) -> str:
    """Format search results as human-readable text."""
    lines = []

    # Header
    trip_type = "Round trip" if result.return_date else "One way"
    lines.append(f"✈️  {result.origin} → {result.destination}")
    lines.append(f"   {trip_type} · {result.date}" + (f" - {result.return_date}" if result.return_date else ""))

    if result.current_price:
        lines.append(f"   Prices are currently: {result.current_price}")

    lines.append("")

    if not result.flights:
        lines.append("   No flights found.")
        return "\n".join(lines)

    # Flights
    for flight in result.flights:
        best_tag = " ⭐ BEST" if flight.is_best else ""
        price_str = f"${flight.price}" if flight.price else "Price N/A"

        lines.append(f"{'─' * 50}")
        lines.append(f"   {flight.airline}{best_tag}")
        lines.append(f"   🕐 {flight.departure_time} → {flight.arrival_time}" +
                    (f" {flight.arrival_ahead}" if flight.arrival_ahead else ""))
        lines.append(f"   ⏱️  {flight.duration}")

        if flight.stops == 0:
            lines.append("   ✅ Nonstop")
        else:
            stop_text = f"{flight.stops} stop" + ("s" if flight.stops > 1 else "")
            if flight.stop_info:
                stop_text += f" ({flight.stop_info})"
            lines.append(f"   🔄 {stop_text}")

        lines.append(f"   💰 {price_str}")
        lines.append("")

    return "\n".join(lines)


def main(args: Optional[list[str]] = None) -> int:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="Search Google Flights for prices and schedules",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  flight-search DEN LAX --date 2026-03-01
  flight-search JFK LHR --date 2026-06-15 --return 2026-06-22
  flight-search SFO NRT --date 2026-04-01 --class business --adults 2
  flight-search ORD CDG --date 2026-05-01 --output json
        """,
    )

    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--upgrade", action="store_true", help="Upgrade flight-search to latest version")
    parser.add_argument("origin", nargs="?", help="Origin airport code (e.g., DEN, LAX, JFK)")
    parser.add_argument("destination", nargs="?", help="Destination airport code")
    parser.add_argument("--date", "-d", help="Departure date (YYYY-MM-DD)")
    parser.add_argument("--return", "-r", dest="return_date", help="Return date for round trips (YYYY-MM-DD)")
    parser.add_argument("--adults", "-a", type=int, default=1, help="Number of adults (default: 1)")
    parser.add_argument("--children", "-c", type=int, default=0, help="Number of children (default: 0)")
    parser.add_argument(
        "--class", "-C",
        dest="seat_class",
        choices=["economy", "premium-economy", "business", "first"],
        default="economy",
        help="Seat class (default: economy)",
    )
    parser.add_argument("--limit", "-l", type=int, default=10, help="Max results (default: 10)")
    parser.add_argument(
        "--output", "-o",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    parsed = parser.parse_args(args)

    # Handle --upgrade
    if parsed.upgrade:
        return do_upgrade()

    # Validate required args for search
    if not parsed.origin or not parsed.destination:
        parser.error("origin and destination are required (unless using --upgrade)")
    if not parsed.date:
        parser.error("--date is required (unless using --upgrade)")

    # Validate date format and ensure it's not in the past
    try:
        dep_date = datetime.strptime(parsed.date, "%Y-%m-%d").date()
        today = datetime.now().date()
        if dep_date < today:
            print(f"Error: Departure date {parsed.date} is in the past. Use a future date.", file=sys.stderr)
            return 1
    except ValueError:
        print(f"Error: Invalid date format '{parsed.date}'. Use YYYY-MM-DD.", file=sys.stderr)
        return 1

    if parsed.return_date:
        try:
            ret_date = datetime.strptime(parsed.return_date, "%Y-%m-%d").date()
            if ret_date < dep_date:
                print("Error: Return date must be after departure date.", file=sys.stderr)
                return 1
        except ValueError:
            print(f"Error: Invalid return date format '{parsed.return_date}'. Use YYYY-MM-DD.", file=sys.stderr)
            return 1

    try:
        # Suppress fast-flights' noisy output (it dumps raw page content on errors)
        captured_out = io.StringIO()
        captured_err = io.StringIO()
        with redirect_stdout(captured_out), redirect_stderr(captured_err):
            result = search_flights(
                origin=parsed.origin.upper(),
                destination=parsed.destination.upper(),
                date=parsed.date,
                return_date=parsed.return_date,
                adults=parsed.adults,
                children=parsed.children,
                seat_class=parsed.seat_class,
                max_results=parsed.limit,
            )

        if parsed.output == "json":
            print(json.dumps(result.to_dict(), indent=2))
        else:
            print(format_text_output(result))

        return 0

    except Exception as err:
        # Clean up error message - fast-flights can include page garbage
        err_str = str(err)
        # If error is too long or contains HTML-like content, simplify it
        if len(err_str) > 200 or "Skip to main content" in err_str or "<" in err_str:
            err_str = "No flights found. Check your airports and dates."

        if parsed.output == "json":
            print(json.dumps({"error": err_str}), file=sys.stderr)
        else:
            print(f"Error: {err_str}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### flight_search/search.py

```python
"""Google Flights search wrapper using fast-flights."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Flight:
    """Represents a single flight option."""

    airline: str
    departure_time: str
    arrival_time: str
    duration: str
    stops: int
    stop_info: Optional[str]
    price: Optional[int]
    is_best: bool
    arrival_ahead: Optional[str]  # e.g., "+1" for next day arrival

    def to_dict(self) -> dict:
        return {
            "airline": self.airline,
            "departure_time": self.departure_time,
            "arrival_time": self.arrival_time,
            "duration": self.duration,
            "stops": self.stops,
            "stop_info": self.stop_info,
            "price": self.price,
            "is_best": self.is_best,
            "arrival_ahead": self.arrival_ahead,
        }


@dataclass
class SearchResult:
    """Results from a flight search."""

    flights: list[Flight]
    current_price: Optional[str]  # "low", "typical", or "high"
    origin: str
    destination: str
    date: str
    return_date: Optional[str]

    def to_dict(self) -> dict:
        return {
            "origin": self.origin,
            "destination": self.destination,
            "date": self.date,
            "return_date": self.return_date,
            "current_price": self.current_price,
            "flights": [f.to_dict() for f in self.flights],
        }


def search_flights(
    origin: str,
    destination: str,
    date: str,
    return_date: Optional[str] = None,
    adults: int = 1,
    children: int = 0,
    seat_class: str = "economy",
    max_results: int = 20,
) -> SearchResult:
    """
    Search for flights on Google Flights.

    Args:
        origin: Origin airport code (e.g., "DEN", "LAX")
        destination: Destination airport code
        date: Departure date (YYYY-MM-DD)
        return_date: Return date for round trips (YYYY-MM-DD)
        adults: Number of adult passengers
        children: Number of child passengers
        seat_class: Seat class (economy, premium-economy, business, first)
        max_results: Maximum number of results to return

    Returns:
        SearchResult with flight options
    """
    from fast_flights import FlightData, Passengers, get_flights

    # Map seat class names
    seat_map = {
        "economy": "economy",
        "premium-economy": "premium-economy",
        "business": "business",
        "first": "first",
    }
    seat = seat_map.get(seat_class.lower(), "economy")

    # Build flight data
    flight_data = [FlightData(date=date, from_airport=origin, to_airport=destination)]

    # Add return flight for round trips
    trip = "one-way"
    if return_date:
        flight_data.append(FlightData(date=return_date, from_airport=destination, to_airport=origin))
        trip = "round-trip"

    # Build passengers
    passengers = Passengers(
        adults=adults,
        children=children,
        infants_in_seat=0,
        infants_on_lap=0,
    )

    # Perform search
    # Use "common" mode (direct scraping) - "fallback" requires a token
    result = get_flights(
        flight_data=flight_data,
        trip=trip,
        seat=seat,
        passengers=passengers,
        fetch_mode="common",
    )

    # Convert results
    flights = []
    for flight in result.flights[:max_results]:
        # Parse price - it might be a string like "$123" or an int
        price = None
        if flight.price:
            price_str = str(flight.price)
            # Remove currency symbols and commas
            price_clean = price_str.replace("$", "").replace(",", "").strip()
            try:
                price = int(price_clean)
            except ValueError:
                pass

        flights.append(Flight(
            airline=flight.name or "Unknown",
            departure_time=flight.departure or "",
            arrival_time=flight.arrival or "",
            duration=flight.duration or "",
            stops=flight.stops if isinstance(flight.stops, int) else 0,
            stop_info=str(flight.stops) if flight.stops and not isinstance(flight.stops, int) else None,
            price=price,
            is_best=flight.is_best or False,
            arrival_ahead=flight.arrival_time_ahead,
        ))

    return SearchResult(
        flights=flights,
        current_price=result.current_price,
        origin=origin,
        destination=destination,
        date=date,
        return_date=return_date,
    )
```

### install.sh

```shell
#!/bin/bash
set -e

echo "✈️  Installing flight-search..."

if command -v uv &>/dev/null; then
  echo "Using uv..."
  uv tool install flight-search
elif command -v pipx &>/dev/null; then
  echo "Using pipx..."
  pipx install flight-search
elif command -v pip3 &>/dev/null; then
  echo "Using pip3..."
  pip3 install --user flight-search
elif command -v pip &>/dev/null; then
  echo "Using pip..."
  pip install --user flight-search
else
  echo "❌ No Python package manager found (uv, pipx, or pip)"
  echo "Install uv: curl -LsSf https://astral.sh/uv/install.sh | sh"
  exit 1
fi

echo ""
echo "✅ flight-search installed!"
echo ""
echo "Try it:"
echo "  flight-search DEN LAX --date 2025-03-01"
```

### pyproject.toml

```toml
[project]
name = "flight-search"
version = "0.1.7"
description = "CLI tool to search Google Flights - prices, times, and airlines"
readme = "README.md"
license = "MIT"
requires-python = ">=3.9"
authors = [
    { name = "Aaron Levin", email = "awlevin@comcast.net" }
]
keywords = ["flights", "google-flights", "cli", "travel", "scraper"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Environment :: Console",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
]
dependencies = [
    "fast-flights>=2.0",
]

[project.scripts]
flight-search = "flight_search.cli:main"

[project.urls]
Homepage = "https://github.com/Olafs-World/flight-search"
Repository = "https://github.com/Olafs-World/flight-search"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["flight_search"]

[tool.ruff]
line-length = 100
target-version = "py39"

[tool.ruff.lint]
select = ["E", "F", "W"]
ignore = ["E501"]

[dependency-groups]
dev = [
    "pytest>=8.4.2",
    "ruff>=0.15.0",
]
```

### pytest.ini

```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = -v --tb=short
```

### tests/__init__.py

```python
```

### tests/test_cli.py

```python
"""Tests for the CLI."""

import json
from unittest.mock import patch

from flight_search.cli import main, format_text_output
from flight_search.search import Flight, SearchResult


class TestFormatTextOutput:
    """Tests for text output formatting."""

    def test_format_one_way(self):
        flight = Flight(
            airline="United",
            departure_time="10:00 AM",
            arrival_time="12:30 PM",
            duration="2 hr 30 min",
            stops=0,
            stop_info=None,
            price=199,
            is_best=True,
            arrival_ahead=None,
        )

        result = SearchResult(
            flights=[flight],
            current_price="typical",
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        output = format_text_output(result)

        assert "DEN → LAX" in output
        assert "One way" in output
        assert "2026-03-01" in output
        assert "United" in output
        assert "BEST" in output
        assert "$199" in output
        assert "Nonstop" in output

    def test_format_round_trip(self):
        result = SearchResult(
            flights=[],
            current_price="low",
            origin="JFK",
            destination="LHR",
            date="2026-06-15",
            return_date="2026-06-22",
        )

        output = format_text_output(result)

        assert "Round trip" in output
        assert "2026-06-15 - 2026-06-22" in output

    def test_format_with_stops(self):
        flight = Flight(
            airline="Delta",
            departure_time="8:00 AM",
            arrival_time="5:00 PM",
            duration="9 hr",
            stops=1,
            stop_info="ATL",
            price=299,
            is_best=False,
            arrival_ahead=None,
        )

        result = SearchResult(
            flights=[flight],
            current_price=None,
            origin="LAX",
            destination="JFK",
            date="2026-04-01",
            return_date=None,
        )

        output = format_text_output(result)

        assert "1 stop" in output

    def test_format_no_flights(self):
        result = SearchResult(
            flights=[],
            current_price=None,
            origin="ABC",
            destination="XYZ",
            date="2026-01-01",
            return_date=None,
        )

        output = format_text_output(result)

        assert "No flights found" in output

    def test_format_next_day_arrival(self):
        flight = Flight(
            airline="Frontier",
            departure_time="11:00 PM",
            arrival_time="1:00 AM",
            duration="3 hr",
            stops=0,
            stop_info=None,
            price=84,
            is_best=True,
            arrival_ahead="+1",
        )

        result = SearchResult(
            flights=[flight],
            current_price="typical",
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        output = format_text_output(result)

        assert "+1" in output


class TestCLI:
    """Tests for CLI main function."""

    @patch("flight_search.cli.search_flights")
    def test_basic_search(self, mock_search):
        """Test basic CLI invocation."""
        mock_search.return_value = SearchResult(
            flights=[],
            current_price="typical",
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        result = main(["DEN", "LAX", "--date", "2026-03-01"])

        assert result == 0
        mock_search.assert_called_once()

    @patch("flight_search.cli.search_flights")
    def test_json_output(self, mock_search, capsys):
        """Test JSON output format."""
        flight = Flight(
            airline="United",
            departure_time="10:00 AM",
            arrival_time="12:30 PM",
            duration="2 hr 30 min",
            stops=0,
            stop_info=None,
            price=199,
            is_best=True,
            arrival_ahead=None,
        )

        mock_search.return_value = SearchResult(
            flights=[flight],
            current_price="typical",
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        result = main(["DEN", "LAX", "--date", "2026-03-01", "--output", "json"])

        assert result == 0

        captured = capsys.readouterr()
        data = json.loads(captured.out)

        assert data["origin"] == "DEN"
        assert data["destination"] == "LAX"
        assert len(data["flights"]) == 1

    @patch("flight_search.cli.search_flights")
    def test_round_trip(self, mock_search):
        """Test round trip arguments."""
        mock_search.return_value = SearchResult(
            flights=[],
            current_price=None,
            origin="JFK",
            destination="LHR",
            date="2026-06-15",
            return_date="2026-06-22",
        )

        main(["JFK", "LHR", "-d", "2026-06-15", "-r", "2026-06-22"])

        call_kwargs = mock_search.call_args[1]
        assert call_kwargs["return_date"] == "2026-06-22"

    @patch("flight_search.cli.search_flights")
    def test_passengers_and_class(self, mock_search):
        """Test passenger count and class arguments."""
        mock_search.return_value = SearchResult(
            flights=[],
            current_price=None,
            origin="SFO",
            destination="NRT",
            date="2026-04-01",
            return_date=None,
        )

        main(["SFO", "NRT", "-d", "2026-04-01", "-a", "2", "-c", "1", "-C", "business"])

        call_kwargs = mock_search.call_args[1]
        assert call_kwargs["adults"] == 2
        assert call_kwargs["children"] == 1
        assert call_kwargs["seat_class"] == "business"

    @patch("flight_search.cli.search_flights")
    def test_uppercase_airports(self, mock_search):
        """Test that airport codes are uppercased."""
        mock_search.return_value = SearchResult(
            flights=[],
            current_price=None,
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        main(["den", "lax", "-d", "2026-03-01"])

        call_kwargs = mock_search.call_args[1]
        assert call_kwargs["origin"] == "DEN"
        assert call_kwargs["destination"] == "LAX"

    @patch("flight_search.cli.search_flights")
    def test_error_handling(self, mock_search, capsys):
        """Test error handling."""
        mock_search.side_effect = Exception("API Error")

        result = main(["DEN", "LAX", "-d", "2026-03-01"])

        assert result == 1

        captured = capsys.readouterr()
        assert "Error" in captured.err

    @patch("flight_search.cli.search_flights")
    def test_limit_argument(self, mock_search):
        """Test limit argument."""
        mock_search.return_value = SearchResult(
            flights=[],
            current_price=None,
            origin="DEN",
            destination="LAX",
            date="2026-03-01",
            return_date=None,
        )

        main(["DEN", "LAX", "-d", "2026-03-01", "-l", "5"])

        call_kwargs = mock_search.call_args[1]
        assert call_kwargs["max_results"] == 5
```

### tests/test_search.py

```python
"""Tests for flight search functionality."""

from unittest.mock import patch, MagicMock

from flight_search.search import search_flights, Flight, SearchResult


class TestFlight:
    """Tests for Flight dataclass."""

    def test_flight_to_dict(self):
        flight = Flight(
            airline="United",
            departure_time="10:00 AM",
            arrival_time="1:00 PM",
            duration="3 hr",
            stops=0,
            stop_info=None,
            price=199,
            is_best=True,
            arrival_ahead=None,
        )

        result = flight.to_dict()

        assert result["airline"] == "United"
        assert result["price"] == 199
        assert result["is_best"] is True
        assert result["stops"] == 0

    def test_flight_with_stops(self):
        flight = Flight(
            airline="Delta",
            departure_time="8:00 AM",
            arrival_time="5:00 PM",
            duration="9 hr",
            stops=1,
            stop_info="ATL",
            price=299,
            is_best=False,
            arrival_ahead=None,
        )

        assert flight.stops == 1
        assert flight.stop_info == "ATL"

    def test_flight_next_day_arrival(self):
        flight = Flight(
            airline="American",
            departure_time="11:00 PM",
            arrival_time="6:00 AM",
            duration="7 hr",
            stops=0,
            stop_info=None,
            price=350,
            is_best=False,
            arrival_ahead="+1",
        )

        assert flight.arrival_ahead == "+1"


class TestSearchResult:
    """Tests for SearchResult dataclass."""

    def test_search_result_to_dict(self):
        flight = Flight(
            airline="Southwest",
            departure_time="2:00 PM",
            arrival_time="4:30 PM",
            duration="2 hr 30 min",
            stops=0,
            stop_info=None,
            price=150,
            is_best=True,
            arrival_ahead=None,
        )

        result = SearchResult(
            flights=[flight],
            current_price="low",
            origin="DEN",
            destination="LAX",
            date="2025-03-01",
            return_date=None,
        )

        data = result.to_dict()

        assert data["origin"] == "DEN"
        assert data["destination"] == "LAX"
        assert data["current_price"] == "low"
        assert len(data["flights"]) == 1
        assert data["flights"][0]["airline"] == "Southwest"

    def test_round_trip_result(self):
        result = SearchResult(
            flights=[],
            current_price="typical",
            origin="JFK",
            destination="LHR",
            date="2025-06-15",
            return_date="2025-06-22",
        )

        data = result.to_dict()

        assert data["date"] == "2025-06-15"
        assert data["return_date"] == "2025-06-22"


class TestSearchFlights:
    """Tests for search_flights function."""

    @patch("fast_flights.get_flights")
    def test_basic_search(self, mock_get_flights):
        """Test basic one-way search."""
        # Mock flight result
        mock_flight = MagicMock()
        mock_flight.name = "United"
        mock_flight.departure = "10:00 AM"
        mock_flight.arrival = "12:30 PM"
        mock_flight.duration = "2 hr 30 min"
        mock_flight.stops = 0
        mock_flight.price = "$199"
        mock_flight.is_best = True
        mock_flight.arrival_time_ahead = None

        mock_result = MagicMock()
        mock_result.flights = [mock_flight]
        mock_result.current_price = "typical"

        mock_get_flights.return_value = mock_result

        result = search_flights(
            origin="DEN",
            destination="LAX",
            date="2025-03-01",
        )

        assert result.origin == "DEN"
        assert result.destination == "LAX"
        assert len(result.flights) == 1
        assert result.flights[0].airline == "United"
        assert result.flights[0].price == 199

    @patch("fast_flights.get_flights")
    def test_round_trip_search(self, mock_get_flights):
        """Test round trip search."""
        mock_result = MagicMock()
        mock_result.flights = []
        mock_result.current_price = "high"

        mock_get_flights.return_value = mock_result

        search_flights(
            origin="JFK",
            destination="LHR",
            date="2025-06-15",
            return_date="2025-06-22",
        )

        # Verify get_flights was called with round-trip
        call_kwargs = mock_get_flights.call_args[1]
        assert call_kwargs["trip"] == "round-trip"
        assert len(call_kwargs["flight_data"]) == 2

    @patch("fast_flights.get_flights")
    def test_passengers(self, mock_get_flights):
        """Test passenger count handling."""
        mock_result = MagicMock()
        mock_result.flights = []
        mock_result.current_price = None

        mock_get_flights.return_value = mock_result

        search_flights(
            origin="SFO",
            destination="NRT",
            date="2025-04-01",
            adults=2,
            children=1,
        )

        # Just verify the function was called with passengers
        call_kwargs = mock_get_flights.call_args[1]
        assert "passengers" in call_kwargs

    @patch("fast_flights.get_flights")
    def test_seat_class(self, mock_get_flights):
        """Test seat class mapping."""
        mock_result = MagicMock()
        mock_result.flights = []
        mock_result.current_price = None

        mock_get_flights.return_value = mock_result

        search_flights(
            origin="ORD",
            destination="CDG",
            date="2025-05-01",
            seat_class="business",
        )

        call_kwargs = mock_get_flights.call_args[1]
        assert call_kwargs["seat"] == "business"

    @patch("fast_flights.get_flights")
    def test_price_parsing(self, mock_get_flights):
        """Test various price formats."""
        # Test with different price formats
        mock_flight = MagicMock()
        mock_flight.name = "Test"
        mock_flight.departure = "10:00 AM"
        mock_flight.arrival = "12:00 PM"
        mock_flight.duration = "2 hr"
        mock_flight.stops = 0
        mock_flight.is_best = False
        mock_flight.arrival_time_ahead = None
        mock_flight.price = "$1,234"  # With comma

        mock_result = MagicMock()
        mock_result.flights = [mock_flight]
        mock_result.current_price = None

        mock_get_flights.return_value = mock_result

        result = search_flights(
            origin="LAX",
            destination="JFK",
            date="2025-03-01",
        )

        assert result.flights[0].price == 1234

    @patch("fast_flights.get_flights")
    def test_max_results(self, mock_get_flights):
        """Test max results limiting."""
        # Create 10 mock flights
        mock_flights = []
        for i in range(10):
            f = MagicMock()
            f.name = f"Airline {i}"
            f.departure = "10:00 AM"
            f.arrival = "12:00 PM"
            f.duration = "2 hr"
            f.stops = 0
            f.price = 100 + i * 10
            f.is_best = i == 0
            f.arrival_time_ahead = None
            mock_flights.append(f)

        mock_result = MagicMock()
        mock_result.flights = mock_flights
        mock_result.current_price = "typical"

        mock_get_flights.return_value = mock_result

        result = search_flights(
            origin="DEN",
            destination="LAX",
            date="2025-03-01",
            max_results=5,
        )

        assert len(result.flights) == 5
```

