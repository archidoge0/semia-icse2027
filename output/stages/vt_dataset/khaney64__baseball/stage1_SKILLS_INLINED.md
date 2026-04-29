---
name: baseball
description: >
  Fetch MLB game schedules, live game status, box scores, player search, and season
  statistics via the MLB Stats API. Use when the user asks about baseball games,
  scores, who is playing today, game results, live updates, pitching matchups,
  MLB schedule information, player lookups, or player stats.
metadata: {"openclaw":{"emoji":"⚾","requires":{"bins":["python3"]}}}
---

# Baseball — MLB Game Tracker

Fetch real-time MLB game schedules, live game status, box scores, player search, and season statistics via the MLB Stats API.

## Quick Start

```bash
# List today's games
python scripts/baseball.py games

# Live game status for the Phillies
python scripts/baseball.py live PHI

# Box score for a specific game
python scripts/baseball.py score 718415

# Box score for last Tuesday's Phillies game
python scripts/baseball.py score PHI --date 02/15/2026

# Search for a player
python scripts/baseball.py player Judge

# Search with team filter
python scripts/baseball.py player Wheeler --team PHI

# Player season stats by ID
python scripts/baseball.py stats 592450

# Player season stats by name
python scripts/baseball.py stats Aaron Judge --season 2025
```

## Usage

### List Teams

```bash
# Show all team abbreviations
python scripts/baseball.py teams
```

### List Games

```bash
# Today's games
python scripts/baseball.py games

# Games on a specific date
python scripts/baseball.py games --date 09/15/2025

# Next 7 days of games
python scripts/baseball.py games --days 7

# Upcoming week for a specific team
python scripts/baseball.py games --team PHI --days 7

# Filter by team
python scripts/baseball.py games --team PHI

# JSON output
python scripts/baseball.py games --format json
```

### Live Game Status

Show live count, runners, batter/pitcher matchup, and line score for an in-progress game.

```bash
# By team abbreviation (finds today's game)
python scripts/baseball.py live PHI

# By game PK
python scripts/baseball.py live 718415

# Game status from a specific date
python scripts/baseball.py live NYY --date 02/10/2026

# JSON output
python scripts/baseball.py live PHI --format json
```

### Box Score

Show the line score for any game (in-progress or final).

```bash
# By team abbreviation (today's game)
python scripts/baseball.py score PHI

# By game PK (works for any game, past or present)
python scripts/baseball.py score 718415

# By team abbreviation for a past date
python scripts/baseball.py score PHI --date 02/15/2026

# JSON output
python scripts/baseball.py score PHI --format json
```

### Search Players

```bash
# Search by last name
python scripts/baseball.py player Judge

# Search by full name
python scripts/baseball.py player Aaron Judge

# Filter by team
python scripts/baseball.py player Wheeler --team PHI

# JSON output
python scripts/baseball.py player Judge --format json
```

### Player Stats

```bash
# By player ID (from player search results)
python scripts/baseball.py stats 592450

# By player name (auto-resolves if unique match)
python scripts/baseball.py stats Aaron Judge

# Specific season
python scripts/baseball.py stats Aaron Judge --season 2024

# JSON output
python scripts/baseball.py stats 592450 --format json
```

## Output Format

### Text (Default)

**games:**

```
MLB Games - 09/15/2025
Away              Record     Home              Record     Time       Status               Game ID
-----------------------------------------------------------------------------------------------
PHI Phillies      85-62      NYM Mets          80-67      7:10 PM    In Progress          718415
BOS Red Sox       72-75      TB Rays           78-69      6:40 PM    Final (5-3)          718420
```

**live:**

```
PHI Phillies 3  @  NYM Mets 5
  Top 6th  |  1 out  |  2-1 count
  Bases: 1B [X]  2B [ ]  3B [X]
  AB: Kyle Schwarber  vs  P: Sean Manaea
  Last: Trea Turner singled on a line drive to left field.

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  -  -  -    3  7  1
NYM    2  0  0  1  2  0  -  -  -    5  9  0
```

**score:**

```
Final: PHI Phillies 6  @  NYM Mets 4

       1  2  3  4  5  6  7  8  9    R  H  E
PHI    0  1  0  2  0  0  2  0  1    6  11  0
NYM    2  0  0  1  2  0  0  0  0    4   9  1
```

**player:**

```
Player Search: "Judge"
ID         Name                      Pos   Team                 #     B/T   Age
--------------------------------------------------------------------------------
592450     Aaron Judge               RF    NYY Yankees          99    R/R   33
```

**stats (batting):**

```
Aaron Judge  #99  RF  |  New York Yankees  |  R/R  |  Age 33
2025 Season Batting Statistics
  G     AB    R     H    2B   3B   HR   RBI   SB   BB    K    AVG    OBP    SLG    OPS
  152   541   137   179  30   2    53   114   12   124   160  .331   .457   .688   1.145
```

**stats (pitching):**

```
Zack Wheeler  #45  P  |  Philadelphia Phillies  |  L/R  |  Age 35
2025 Season Pitching Statistics
  G    GS   W    L    ERA    IP      H    R    ER   HR   SO   BB   SV   HLD  WHIP   K/9    BB/9
  30   30   14   6    2.85   198.1   155  68   63   18   210  42   0    0    0.99   9.55   1.91
```

### JSON

```json
{
  "date": "09/15/2025",
  "games": [
    {
      "game_pk": 718415,
      "status": "In Progress",
      "away_team": {"id": 143, "name": "Philadelphia Phillies", "abbreviation": "PHI"},
      "home_team": {"id": 121, "name": "New York Mets", "abbreviation": "NYM"},
      "away_record": "85-62",
      "home_record": "80-67",
      "away_score": 3,
      "home_score": 5,
      "venue": "Citi Field",
      "start_time": "2025-09-15T19:10:00-04:00"
    }
  ]
}
```

**player search (JSON):**

```json
{
  "query": "Judge",
  "players": [
    {
      "id": 592450,
      "full_name": "Aaron Judge",
      "position": "RF",
      "position_name": "Right Fielder",
      "primary_number": "99",
      "bats": "R",
      "throws": "R",
      "age": 33,
      "team": "New York Yankees",
      "team_abbreviation": "NYY",
      "active": true
    }
  ]
}
```

## Output Fields

- **game_pk** — Unique MLB game identifier
- **status** — Game state: Scheduled, Pre-Game, Warmup, In Progress, Final, Postponed, etc.
- **away_team / home_team** — Team id, full name, and abbreviation
- **away_record / home_record** — Win-loss record (schedule only)
- **away_score / home_score** — Current or final score
- **inning / inning_half** — Current inning number and half (Top/Bottom)
- **balls / strikes / outs** — Current count
- **runners** — Base occupancy: first, second, third (true/false)
- **matchup** — Current batter and pitcher names
- **last_play** — Description of the last completed play
- **line_score** — Inning-by-inning runs with R/H/E totals
- **venue** — Ballpark name
- **start_time** — Scheduled start in local time (ISO 8601)
- **id** — MLB player identifier (use with `stats` command)
- **full_name** — Player's full name
- **position** — Position abbreviation (RF, P, C, SS, etc.)
- **primary_number** — Jersey number
- **bats / throws** — Batting side and throwing hand (R, L, S)
- **batting** — Season batting stats (avg, obp, slg, ops, hr, rbi, etc.)
- **pitching** — Season pitching stats (era, wins, losses, whip, strikeouts, etc.)

## Team Abbreviations

Run `python scripts/baseball.py teams` to list all abbreviations. Partial team names also work (e.g., "Phillies", "Dodgers", "Red Sox").

ARI, ATL, BAL, BOS, CHC, CWS, CIN, CLE, COL, DET, HOU, KC, LAA, LAD, MIA, MIL, MIN, NYM, NYY, OAK, PHI, PIT, SD, SF, SEA, STL, TB, TEX, TOR, WSH

## Notes

- Data is sourced from the MLB Stats API. See [copyright](http://gdx.mlb.com/components/copyright.txt).
- The MLB Stats API is free and open — no API key or authentication is required. Please don't abuse it. Excessive requests (rapid polling, bulk scraping, etc.) may result in your IP being blocked. When checking live games, poll no more than once every 15 seconds.
- The `live` and `score` commands accept either a numeric game PK or a team abbreviation. When using an abbreviation, the script looks up today's schedule to find the team's game. Use `--date MM/DD/YYYY` to look up a game on a different date.
- The `games` text output includes a Game ID column. Use this ID with `score` or `live` to drill into a specific game — especially useful for doubleheaders where team abbreviation alone is ambiguous.
- The `player` command searches active MLB players. Use `stats <ID>` with the player ID from search results to view season statistics.
- The `stats` command accepts either a numeric player ID or a player name. If a name matches multiple players, you'll be prompted to use a specific ID.
- During the offseason, use `--season` to view stats from a previous year (e.g., `--season 2025`).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "khaney64",
  "slug": "baseball",
  "displayName": "Baseball",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771603483339,
    "commit": "https://github.com/openclaw/skills/commit/22107643b0a38ca0c34d940d465266ba94ee61f9"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1771553754218,
      "commit": "https://github.com/openclaw/skills/commit/08bf043ea5d63037a6e3dc220853cac2d26162bb"
    }
  ]
}
```

### scripts/baseball.py

```python
#!/usr/bin/env python3
"""
Baseball — MLB game schedules, live status, box scores, player search, and stats.

Usage:
    python scripts/baseball.py games [--team PHI] [--date MM/DD/YYYY] [--format text|json]
    python scripts/baseball.py live <gamePk_or_team> [--date MM/DD/YYYY] [--format text|json]
    python scripts/baseball.py score <gamePk_or_team> [--date MM/DD/YYYY] [--format text|json]
    python scripts/baseball.py player <name> [--team PHI] [--format text|json]
    python scripts/baseball.py stats <player> [--season 2025] [--format text|json]
"""

import argparse
import json
import sys
from datetime import datetime, timedelta

from mlb_api import (
    fetch_schedule, fetch_live_game, lookup_team, MLB_TEAMS,
    search_players, fetch_player_stats,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _format_start_time(dt):
    """Format a datetime as a short local time string like '7:10 PM'."""
    if dt is None:
        return "TBD"
    return dt.strftime("%I:%M %p").lstrip("0")


def _ordinal(n):
    """Return ordinal string: 1 -> '1st', 2 -> '2nd', etc."""
    if 11 <= (n % 100) <= 13:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def _resolve_game_pk(arg, date=None):
    """Resolve a game PK from a numeric string or team abbreviation.

    If arg is numeric, return it as an integer.
    If alphabetic, look up the schedule for that team's game on the given date
    (defaults to today).
    """
    if arg.isdigit():
        return int(arg)

    abbr, team_info = lookup_team(arg)
    if abbr is None:
        print(f"Error: Unknown team '{arg}'.", file=sys.stderr)
        print("Run 'baseball.py teams' to see valid abbreviations.", file=sys.stderr)
        sys.exit(1)

    team_name = team_info["name"]
    lookup_date = date if date else datetime.now().strftime("%m/%d/%Y")
    games = fetch_schedule(lookup_date)

    if not games:
        print(f"Error: No games scheduled for {lookup_date}.", file=sys.stderr)
        sys.exit(1)

    for game in games:
        if game.away_team.abbreviation == abbr or game.home_team.abbreviation == abbr:
            return game.game_pk

    print(f"Error: {team_name} ({abbr}) is not playing on {lookup_date}.", file=sys.stderr)
    sys.exit(1)


# ---------------------------------------------------------------------------
# games subcommand
# ---------------------------------------------------------------------------

def _status_display(game):
    """Short status string for the games table."""
    status = game.status
    if status == "Final":
        if game.away_score or game.home_score:
            return f"Final ({game.away_score}-{game.home_score})"
        return "Final"
    if status in ("In Progress", "Manager Challenge"):
        return "In Progress"
    if status in ("Scheduled", "Pre-Game", "Warmup"):
        return _format_start_time(game.start_time)
    return status


def cmd_games(args):
    start_date = args.date if args.date else datetime.now().strftime("%m/%d/%Y")
    end_date = None

    if args.days and args.days > 1:
        try:
            start_dt = datetime.strptime(start_date, "%m/%d/%Y")
        except ValueError:
            print(f"Error: Invalid date format '{start_date}'. Use MM/DD/YYYY.", file=sys.stderr)
            sys.exit(1)
        end_dt = start_dt + timedelta(days=args.days - 1)
        end_date = end_dt.strftime("%m/%d/%Y")

    games = fetch_schedule(start_date, end_date)

    # Filter by team
    team_abbr = None
    if args.team:
        team_abbr, _ = lookup_team(args.team)
        if team_abbr is None:
            print(f"Error: Unknown team '{args.team}'.", file=sys.stderr)
            print("Run 'baseball.py teams' to see valid abbreviations.", file=sys.stderr)
            sys.exit(1)
        games = [
            g for g in games
            if g.away_team.abbreviation == team_abbr or g.home_team.abbreviation == team_abbr
        ]

    date_label = start_date if not end_date else f"{start_date} - {end_date}"

    if not games:
        msg = f"No games found for {date_label}"
        if args.team:
            msg += f" (team: {args.team.upper()})"
        if args.format == "json":
            print(json.dumps({"date": date_label, "games": []}, indent=2))
        else:
            print(msg)
        return

    if args.format == "json":
        output = {
            "date": date_label,
            "games": [g.to_dict() for g in games],
        }
        print(json.dumps(output, indent=2))
    else:
        _output_games_text(date_label, games, multi_day=bool(end_date))


def _output_games_text(date_label, games, multi_day=False):
    print(f"MLB Games - {date_label}")
    header = f"{'Away':<17} {'Record':<10} {'Home':<17} {'Record':<10} {'Time':<10} {'Status':<20} {'Game ID'}"
    print(header)
    print("-" * 95)

    current_date = None
    for g in games:
        # Print date separator for multi-day ranges
        if multi_day:
            game_date = getattr(g, "date_label", "")
            if game_date and game_date != current_date:
                if current_date is not None:
                    print()
                print(f"  {game_date}")
                current_date = game_date

        away_label = f"{g.away_team.abbreviation} {g.away_team.name.split()[-1]}"
        home_label = f"{g.home_team.abbreviation} {g.home_team.name.split()[-1]}"
        time_str = _format_start_time(g.start_time)
        status = _status_display(g)
        print(
            f"{away_label:<17} {g.away_record:<10} "
            f"{home_label:<17} {g.home_record:<10} "
            f"{time_str:<10} {status:<20} {g.game_pk}"
        )


# ---------------------------------------------------------------------------
# live subcommand
# ---------------------------------------------------------------------------

def cmd_live(args):
    game_pk = _resolve_game_pk(args.game, date=args.date)
    game = fetch_live_game(game_pk)

    if game is None:
        print(f"Error: Could not fetch live data for game {game_pk}.", file=sys.stderr)
        sys.exit(1)

    if args.format == "json":
        print(json.dumps(game.to_dict(), indent=2))
    else:
        _output_live_text(game)


def _output_live_text(game):
    away = game.away_team
    home = game.home_team

    # Header line
    away_label = f"{away.abbreviation} {away.name.split()[-1]}"
    home_label = f"{home.abbreviation} {home.name.split()[-1]}"
    print(f"{away_label} {game.away_score}  @  {home_label} {game.home_score}")

    # Status line
    if game.status in ("In Progress", "Manager Challenge"):
        half = "Top" if game.inning_half == "Top" else "Bot"
        inning_str = _ordinal(game.inning)
        outs_str = f"{game.outs} out{'s' if game.outs != 1 else ''}"
        count_str = f"{game.balls}-{game.strikes} count"
        print(f"  {half} {inning_str}  |  {outs_str}  |  {count_str}")

        # Runners
        first = "[X]" if game.runners["first"] else "[ ]"
        second = "[X]" if game.runners["second"] else "[ ]"
        third = "[X]" if game.runners["third"] else "[ ]"
        print(f"  Bases: 1B {first}  2B {second}  3B {third}")

        # Matchup
        if game.matchup:
            print(f"  AB: {game.matchup.batter_name}  vs  P: {game.matchup.pitcher_name}")

        # Last play
        if game.last_play and game.last_play.description:
            print(f"  Last: {game.last_play.description}")
    else:
        print(f"  Status: {game.status}")

    print()
    _output_linescore_text(game)


def _output_linescore_text(game):
    """Print the box score line score."""
    innings = game.line_score.innings
    num_innings = max(len(innings), 9)

    # Header
    header = "    "
    for i in range(1, num_innings + 1):
        header += f"{i:>3}"
    header += "    R  H  E"
    print(header)

    # Away line
    away_line = f"{game.away_team.abbreviation:<4}"
    for i in range(num_innings):
        if i < len(innings):
            away_line += f"{innings[i].away_runs:>3}"
        else:
            away_line += "  -"
    away_line += f"  {game.line_score.away_runs:>3}{game.line_score.away_hits:>3}{game.line_score.away_errors:>3}"
    print(away_line)

    # Home line
    home_line = f"{game.home_team.abbreviation:<4}"
    for i in range(num_innings):
        if i < len(innings):
            # If current inning, top half, and this is the last inning — home hasn't batted yet
            if (i == len(innings) - 1
                    and game.line_score.is_top_inning
                    and game.status in ("In Progress", "Manager Challenge")):
                home_line += "  -"
            else:
                home_line += f"{innings[i].home_runs:>3}"
        else:
            home_line += "  -"
    home_line += f"  {game.line_score.home_runs:>3}{game.line_score.home_hits:>3}{game.line_score.home_errors:>3}"
    print(home_line)


# ---------------------------------------------------------------------------
# score subcommand
# ---------------------------------------------------------------------------

def cmd_score(args):
    game_pk = _resolve_game_pk(args.game, date=args.date)
    game = fetch_live_game(game_pk)

    if game is None:
        print(f"Error: Could not fetch data for game {game_pk}.", file=sys.stderr)
        sys.exit(1)

    if args.format == "json":
        print(json.dumps(game.to_dict(), indent=2))
    else:
        _output_score_text(game)


def _output_score_text(game):
    away = game.away_team
    home = game.home_team

    away_label = f"{away.abbreviation} {away.name.split()[-1]}"
    home_label = f"{home.abbreviation} {home.name.split()[-1]}"

    if game.status == "Final":
        print(f"Final: {away_label} {game.away_score}  @  {home_label} {game.home_score}")
    else:
        print(f"{game.status}: {away_label} {game.away_score}  @  {home_label} {game.home_score}")

    print()
    _output_linescore_text(game)


# ---------------------------------------------------------------------------
# teams subcommand
# ---------------------------------------------------------------------------

def cmd_teams(args):
    teams = sorted(MLB_TEAMS.items(), key=lambda t: t[0])

    if args.format == "json":
        output = [{"abbreviation": abbr, "name": info["name"]} for abbr, info in teams]
        print(json.dumps({"teams": output}, indent=2))
    else:
        print(f"{'Abbr':<6} {'Team Name'}")
        print("-" * 35)
        for abbr, info in teams:
            print(f"{abbr:<6} {info['name']}")


# ---------------------------------------------------------------------------
# player subcommand
# ---------------------------------------------------------------------------

def cmd_player(args):
    name = " ".join(args.name)
    team_abbr = None
    if args.team:
        team_abbr, _ = lookup_team(args.team)
        if team_abbr is None:
            print(f"Error: Unknown team '{args.team}'.", file=sys.stderr)
            sys.exit(1)

    players = search_players(name, team_abbr=team_abbr)

    if not players:
        msg = f'No active players found for "{name}"'
        if team_abbr:
            msg += f" on {team_abbr}"
        if args.format == "json":
            print(json.dumps({"query": name, "players": []}, indent=2))
        else:
            print(msg)
        return

    if args.format == "json":
        output = {
            "query": name,
            "players": [p.to_dict() for p in players],
        }
        print(json.dumps(output, indent=2))
    else:
        _output_player_search_text(name, players)


def _output_player_search_text(query, players):
    print(f'Player Search: "{query}"')
    print(f"{'ID':<11}{'Name':<26}{'Pos':<6}{'Team':<21}{'#':<6}{'B/T':<6}{'Age'}")
    print("-" * 80)
    for p in players:
        team_label = f"{p.team_abbreviation} {p.team_name.split()[-1]}" if p.team_abbreviation else p.team_name
        bt = f"{p.bats}/{p.throws}" if p.bats and p.throws else ""
        num = p.primary_number if p.primary_number else ""
        age = str(p.current_age) if p.current_age else ""
        print(f"{p.id:<11}{p.full_name:<26}{p.position:<6}{team_label:<21}{num:<6}{bt:<6}{age}")
    if len(players) > 1:
        print(f"\nUse 'stats <ID>' to view a player's season statistics.")


# ---------------------------------------------------------------------------
# stats subcommand
# ---------------------------------------------------------------------------

def cmd_stats(args):
    player_arg = " ".join(args.player)
    season = args.season if args.season else datetime.now().year

    # Determine player ID: numeric or name search
    if player_arg.isdigit():
        player_id = int(player_arg)
    else:
        players = search_players(player_arg)
        if not players:
            print(f'Error: No active players found for "{player_arg}".', file=sys.stderr)
            sys.exit(1)
        if len(players) > 1:
            print(f'Multiple players match "{player_arg}". Use a player ID:', file=sys.stderr)
            for p in players:
                team_label = f"{p.team_abbreviation} {p.team_name.split()[-1]}" if p.team_abbreviation else p.team_name
                print(f"  {p.id:<11}{p.full_name:<26}{p.position:<6}{team_label}", file=sys.stderr)
            sys.exit(1)
        player_id = players[0].id

    result = fetch_player_stats(player_id, season=season)
    if result is None:
        print(f"Error: Could not fetch stats for player {player_id}.", file=sys.stderr)
        sys.exit(1)

    if args.format == "json":
        output = result.to_dict()
        output["season"] = str(season)
        print(json.dumps(output, indent=2))
    else:
        _output_stats_text(result, season)


def _output_stats_text(result, season):
    p = result.player
    team_label = p.team_name if p.team_name else "Free Agent"
    num = f"  #{p.primary_number}" if p.primary_number else ""
    pos = f"  {p.position}" if p.position else ""
    bt = f"{p.bats}/{p.throws}" if p.bats and p.throws else ""
    age = f"Age {p.current_age}" if p.current_age else ""
    parts = [s for s in [bt, age] if s]
    extra = "  |  ".join(parts)
    print(f"{p.full_name}{num}{pos}  |  {team_label}  |  {extra}")

    if result.batting:
        _output_batting_text(result.batting, season)
    if result.pitching:
        _output_pitching_text(result.pitching, season)
    if not result.batting and not result.pitching:
        print(f"No stats available for {season} season.")


def _output_batting_text(b, season):
    print(f"{season} Season Batting Statistics")
    print(
        f"  {'G':<6}{'AB':<6}{'R':<6}{'H':<5}{'2B':<5}{'3B':<5}"
        f"{'HR':<5}{'RBI':<6}{'SB':<5}{'BB':<6}{'K':<6}"
        f"{'AVG':<7}{'OBP':<7}{'SLG':<7}{'OPS'}"
    )
    print(
        f"  {b.games_played:<6}{b.at_bats:<6}{b.runs:<6}{b.hits:<5}"
        f"{b.doubles:<5}{b.triples:<5}{b.home_runs:<5}{b.rbi:<6}"
        f"{b.stolen_bases:<5}{b.walks:<6}{b.strikeouts:<6}"
        f"{b.avg:<7}{b.obp:<7}{b.slg:<7}{b.ops}"
    )


def _output_pitching_text(pit, season):
    print(f"{season} Season Pitching Statistics")
    print(
        f"  {'G':<5}{'GS':<5}{'W':<5}{'L':<5}{'ERA':<7}{'IP':<8}"
        f"{'H':<5}{'R':<5}{'ER':<5}{'HR':<5}{'SO':<5}{'BB':<5}"
        f"{'SV':<5}{'HLD':<5}{'WHIP':<7}{'K/9':<7}{'BB/9'}"
    )
    print(
        f"  {pit.games_played:<5}{pit.games_started:<5}{pit.wins:<5}{pit.losses:<5}"
        f"{pit.era:<7}{pit.innings_pitched:<8}{pit.hits:<5}{pit.runs:<5}"
        f"{pit.earned_runs:<5}{pit.home_runs:<5}{pit.strikeouts:<5}{pit.walks:<5}"
        f"{pit.saves:<5}{pit.holds:<5}{pit.whip:<7}{pit.strikeouts_per_9:<7}"
        f"{pit.walks_per_9}"
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="MLB game schedules, live status, box scores, player search, and stats"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # teams
    teams_parser = subparsers.add_parser("teams", help="List all MLB team abbreviations")
    teams_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    # games
    games_parser = subparsers.add_parser("games", help="List games for a date")
    games_parser.add_argument("--team", help="Filter by team abbreviation (e.g., PHI)")
    games_parser.add_argument("--date", help="Start date in MM/DD/YYYY format (default: today)")
    games_parser.add_argument("--days", type=int, help="Number of days to show (e.g., 7 for a week)")
    games_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    # live
    live_parser = subparsers.add_parser("live", help="Live game status with count, runners, matchup")
    live_parser.add_argument("game", help="Game PK (numeric) or team abbreviation (e.g., PHI)")
    live_parser.add_argument("--date", help="Date to look up team's game (MM/DD/YYYY, default: today)")
    live_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    # score
    score_parser = subparsers.add_parser("score", help="Box score for a game")
    score_parser.add_argument("game", help="Game PK (numeric) or team abbreviation (e.g., PHI)")
    score_parser.add_argument("--date", help="Date to look up team's game (MM/DD/YYYY, default: today)")
    score_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    # player
    player_parser = subparsers.add_parser("player", help="Search for a player by name")
    player_parser.add_argument("name", nargs="+", help="Player name (e.g., Judge or Aaron Judge)")
    player_parser.add_argument("--team", help="Filter by team abbreviation (e.g., PHI)")
    player_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    # stats
    stats_parser = subparsers.add_parser("stats", help="Show player season statistics")
    stats_parser.add_argument("player", nargs="+", help="Player ID (numeric) or name (e.g., Aaron Judge)")
    stats_parser.add_argument("--season", type=int, help="Season year (default: current year)")
    stats_parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    args = parser.parse_args()

    if args.command == "teams":
        cmd_teams(args)
    elif args.command == "games":
        cmd_games(args)
    elif args.command == "live":
        cmd_live(args)
    elif args.command == "score":
        cmd_score(args)
    elif args.command == "player":
        cmd_player(args)
    elif args.command == "stats":
        cmd_stats(args)


if __name__ == "__main__":
    main()
```

### scripts/mlb_api.py

```python
#!/usr/bin/env python3
"""
MLB Stats API Client

Fetches game schedules and live game data from the MLB Stats API.
Standard library only — no external dependencies.
"""

import json
import sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import urlopen


SCHEDULE_URL = "https://statsapi.mlb.com/api/v1/schedule/games"
LIVE_FEED_URL = "https://statsapi.mlb.com/api/v1.1/game/{game_pk}/feed/live"
PLAYER_SEARCH_URL = "https://statsapi.mlb.com/api/v1/people/search"
PLAYER_URL = "https://statsapi.mlb.com/api/v1/people/{player_id}"
PLAYER_STATS_URL = "https://statsapi.mlb.com/api/v1/people/{player_id}/stats"
TIMEOUT_SECONDS = 30

# All 30 MLB teams: abbreviation -> {id, name}
MLB_TEAMS = {
    "ARI": {"id": 109, "name": "Arizona Diamondbacks"},
    "ATL": {"id": 144, "name": "Atlanta Braves"},
    "BAL": {"id": 110, "name": "Baltimore Orioles"},
    "BOS": {"id": 111, "name": "Boston Red Sox"},
    "CHC": {"id": 112, "name": "Chicago Cubs"},
    "CWS": {"id": 145, "name": "Chicago White Sox"},
    "CIN": {"id": 113, "name": "Cincinnati Reds"},
    "CLE": {"id": 114, "name": "Cleveland Guardians"},
    "COL": {"id": 115, "name": "Colorado Rockies"},
    "DET": {"id": 116, "name": "Detroit Tigers"},
    "HOU": {"id": 117, "name": "Houston Astros"},
    "KC":  {"id": 118, "name": "Kansas City Royals"},
    "LAA": {"id": 108, "name": "Los Angeles Angels"},
    "LAD": {"id": 119, "name": "Los Angeles Dodgers"},
    "MIA": {"id": 146, "name": "Miami Marlins"},
    "MIL": {"id": 158, "name": "Milwaukee Brewers"},
    "MIN": {"id": 142, "name": "Minnesota Twins"},
    "NYM": {"id": 121, "name": "New York Mets"},
    "NYY": {"id": 147, "name": "New York Yankees"},
    "OAK": {"id": 133, "name": "Oakland Athletics"},
    "PHI": {"id": 143, "name": "Philadelphia Phillies"},
    "PIT": {"id": 134, "name": "Pittsburgh Pirates"},
    "SD":  {"id": 135, "name": "San Diego Padres"},
    "SF":  {"id": 137, "name": "San Francisco Giants"},
    "SEA": {"id": 136, "name": "Seattle Mariners"},
    "STL": {"id": 138, "name": "St. Louis Cardinals"},
    "TB":  {"id": 139, "name": "Tampa Bay Rays"},
    "TEX": {"id": 140, "name": "Texas Rangers"},
    "TOR": {"id": 141, "name": "Toronto Blue Jays"},
    "WSH": {"id": 120, "name": "Washington Nationals"},
}

# Reverse lookup: team ID -> abbreviation
_TEAM_ID_TO_ABBR = {info["id"]: abbr for abbr, info in MLB_TEAMS.items()}


# ---------------------------------------------------------------------------
# HTTP helper
# ---------------------------------------------------------------------------

def _fetch_json(url):
    """Fetch JSON from a URL using urllib. Returns parsed dict or None on error."""
    try:
        with urlopen(url, timeout=TIMEOUT_SECONDS) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as e:
        print(f"Error: HTTP {e.code} fetching {url}", file=sys.stderr)
    except URLError as e:
        print(f"Error: Network error fetching {url}: {e.reason}", file=sys.stderr)
    except TimeoutError:
        print(f"Error: Request timed out fetching {url}", file=sys.stderr)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON from {url}", file=sys.stderr)
    return None


# ---------------------------------------------------------------------------
# Date/time helper
# ---------------------------------------------------------------------------

def _parse_game_datetime(iso_string):
    """Parse an ISO 8601 datetime string to a local datetime."""
    if not iso_string:
        return None
    try:
        dt = datetime.fromisoformat(iso_string.replace("Z", "+00:00"))
        return dt.astimezone()
    except (ValueError, TypeError):
        return None


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

class Team:
    def __init__(self, data):
        self.id = data.get("id", 0)
        self.name = data.get("name", "")
        self.abbreviation = data.get("abbreviation", "") or _TEAM_ID_TO_ABBR.get(self.id, "")

    def to_dict(self):
        return {"id": self.id, "name": self.name, "abbreviation": self.abbreviation}


class Inning:
    def __init__(self, data):
        self.away_runs = data.get("away", {}).get("runs", 0)
        self.home_runs = data.get("home", {}).get("runs", 0)

    def to_dict(self):
        return {"away_runs": self.away_runs, "home_runs": self.home_runs}


class LineScore:
    def __init__(self, linescore_data):
        self.innings = []
        self.current_inning = linescore_data.get("currentInning", 0)
        self.is_top_inning = linescore_data.get("isTopInning", False)
        self.away_runs = linescore_data.get("teams", {}).get("away", {}).get("runs", 0)
        self.away_hits = linescore_data.get("teams", {}).get("away", {}).get("hits", 0)
        self.away_errors = linescore_data.get("teams", {}).get("away", {}).get("errors", 0)
        self.home_runs = linescore_data.get("teams", {}).get("home", {}).get("runs", 0)
        self.home_hits = linescore_data.get("teams", {}).get("home", {}).get("hits", 0)
        self.home_errors = linescore_data.get("teams", {}).get("home", {}).get("errors", 0)

        for inning_data in linescore_data.get("innings", []):
            self.innings.append(Inning(inning_data))

    def to_dict(self):
        return {
            "innings": [i.to_dict() for i in self.innings],
            "current_inning": self.current_inning,
            "is_top_inning": self.is_top_inning,
            "away": {"runs": self.away_runs, "hits": self.away_hits, "errors": self.away_errors},
            "home": {"runs": self.home_runs, "hits": self.home_hits, "errors": self.home_errors},
        }


class Matchup:
    def __init__(self, matchup_data):
        batter = matchup_data.get("batter", {})
        pitcher = matchup_data.get("pitcher", {})
        self.batter_name = batter.get("fullName", "")
        self.pitcher_name = pitcher.get("fullName", "")

    def to_dict(self):
        return {"batter_name": self.batter_name, "pitcher_name": self.pitcher_name}


class PlayResult:
    def __init__(self, result_data, about_data):
        self.description = result_data.get("description", "")
        self.event_type = result_data.get("event", "")
        self.rbi = result_data.get("rbi", 0)
        self.away_score = result_data.get("awayScore", 0)
        self.home_score = result_data.get("homeScore", 0)

    def to_dict(self):
        return {
            "description": self.description,
            "event_type": self.event_type,
            "rbi": self.rbi,
            "away_score": self.away_score,
            "home_score": self.home_score,
        }


class GameStatus:
    """Full live game data from the live feed endpoint."""

    def __init__(self, game_pk, data):
        self.game_pk = game_pk
        game_data = data.get("gameData", {})
        live_data = data.get("liveData", {})

        # Status
        status_node = game_data.get("status", {})
        self.status = status_node.get("detailedState", "Unknown")

        # Teams
        teams_node = game_data.get("teams", {})
        self.away_team = Team(teams_node.get("away", {}))
        self.home_team = Team(teams_node.get("home", {}))

        # Venue and start time
        venue_node = game_data.get("venue", {})
        self.venue = venue_node.get("name", "")
        datetime_node = game_data.get("datetime", {})
        self.start_time = _parse_game_datetime(datetime_node.get("dateTime"))

        # Line score
        linescore_data = live_data.get("linescore", {})
        self.line_score = LineScore(linescore_data)

        # Score (from linescore totals)
        self.away_score = self.line_score.away_runs
        self.home_score = self.line_score.home_runs

        # Inning info
        self.inning = linescore_data.get("currentInning", 0)
        self.inning_half = "Top" if linescore_data.get("isTopInning", True) else "Bottom"

        # Count and outs
        self.balls = 0
        self.strikes = 0
        self.outs = linescore_data.get("outs", 0)

        # Runners
        self.runners = {"first": False, "second": False, "third": False}

        # Current play data
        self.matchup = None
        self.last_play = None

        plays_node = live_data.get("plays", {})
        current_play = plays_node.get("currentPlay", {})

        if current_play:
            # Count
            count = current_play.get("count", {})
            self.balls = count.get("balls", 0)
            self.strikes = count.get("strikes", 0)
            self.outs = count.get("outs", self.outs)

            # Matchup
            matchup_data = current_play.get("matchup", {})
            if matchup_data:
                self.matchup = Matchup(matchup_data)
                # Runners from matchup
                if "postOnFirst" in matchup_data:
                    self.runners["first"] = True
                if "postOnSecond" in matchup_data:
                    self.runners["second"] = True
                if "postOnThird" in matchup_data:
                    self.runners["third"] = True

            # Last play result
            result_data = current_play.get("result", {})
            about_data = current_play.get("about", {})
            if result_data.get("description"):
                self.last_play = PlayResult(result_data, about_data)

    def to_dict(self):
        result = {
            "game_pk": self.game_pk,
            "status": self.status,
            "venue": self.venue,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "away_team": self.away_team.to_dict(),
            "home_team": self.home_team.to_dict(),
            "away_score": self.away_score,
            "home_score": self.home_score,
            "inning": self.inning,
            "inning_half": self.inning_half,
            "balls": self.balls,
            "strikes": self.strikes,
            "outs": self.outs,
            "runners": self.runners,
            "matchup": self.matchup.to_dict() if self.matchup else None,
            "last_play": self.last_play.to_dict() if self.last_play else None,
            "line_score": self.line_score.to_dict(),
        }
        return result


class GameSummary:
    """Summary game info from the schedule endpoint (no live feed call)."""

    def __init__(self, game_node):
        self.game_pk = game_node.get("gamePk", 0)

        # Status
        status_node = game_node.get("status", {})
        self.status = status_node.get("detailedState", "Unknown")

        # Teams
        teams_node = game_node.get("teams", {})
        away_node = teams_node.get("away", {})
        home_node = teams_node.get("home", {})
        self.away_team = Team(away_node.get("team", {}))
        self.home_team = Team(home_node.get("team", {}))

        # Records
        away_record = away_node.get("leagueRecord", {})
        home_record = home_node.get("leagueRecord", {})
        self.away_record = f"{away_record.get('wins', 0)}-{away_record.get('losses', 0)}"
        self.home_record = f"{home_record.get('wins', 0)}-{home_record.get('losses', 0)}"

        # Score (available for in-progress and final games)
        self.away_score = away_node.get("score", 0)
        self.home_score = home_node.get("score", 0)

        # Venue and time
        venue_node = game_node.get("venue", {})
        self.venue = venue_node.get("name", "")
        self.start_time = _parse_game_datetime(game_node.get("gameDate"))

    def to_dict(self):
        return {
            "game_pk": self.game_pk,
            "status": self.status,
            "away_team": self.away_team.to_dict(),
            "home_team": self.home_team.to_dict(),
            "away_record": self.away_record,
            "home_record": self.home_record,
            "away_score": self.away_score,
            "home_score": self.home_score,
            "venue": self.venue,
            "start_time": self.start_time.isoformat() if self.start_time else None,
        }


class PlayerInfo:
    """Player profile from search or people endpoint."""

    def __init__(self, data):
        self.id = data.get("id", 0)
        self.full_name = data.get("fullName", "")
        self.first_name = data.get("firstName", "")
        self.last_name = data.get("lastName", "")
        self.active = data.get("active", False)
        self.primary_number = data.get("primaryNumber", "")
        self.height = data.get("height", "")
        self.weight = data.get("weight", 0)
        self.birth_date = data.get("birthDate", "")
        self.current_age = data.get("currentAge", 0)
        self.mlb_debut_date = data.get("mlbDebutDate", "")
        pos = data.get("primaryPosition", {})
        self.position = pos.get("abbreviation", "")
        self.position_name = pos.get("name", "")
        self.bats = data.get("batSide", {}).get("code", "")
        self.throws = data.get("pitchHand", {}).get("code", "")
        team = data.get("currentTeam", {})
        self.team_id = team.get("id", 0)
        self.team_name = team.get("name", "")
        self.team_abbreviation = _TEAM_ID_TO_ABBR.get(self.team_id, "")

    def to_dict(self):
        return {
            "id": self.id,
            "full_name": self.full_name,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "active": self.active,
            "primary_number": self.primary_number,
            "height": self.height,
            "weight": self.weight,
            "birth_date": self.birth_date,
            "age": self.current_age,
            "mlb_debut_date": self.mlb_debut_date,
            "position": self.position,
            "position_name": self.position_name,
            "bats": self.bats,
            "throws": self.throws,
            "team_id": self.team_id,
            "team": self.team_name,
            "team_abbreviation": self.team_abbreviation,
        }


class BattingStats:
    """Season batting statistics."""

    def __init__(self, data):
        stat = data.get("stat", {})
        self.season = data.get("season", "")
        self.team_name = data.get("team", {}).get("name", "")
        self.games_played = stat.get("gamesPlayed", 0)
        self.at_bats = stat.get("atBats", 0)
        self.plate_appearances = stat.get("plateAppearances", 0)
        self.runs = stat.get("runs", 0)
        self.hits = stat.get("hits", 0)
        self.doubles = stat.get("doubles", 0)
        self.triples = stat.get("triples", 0)
        self.home_runs = stat.get("homeRuns", 0)
        self.rbi = stat.get("rbi", 0)
        self.stolen_bases = stat.get("stolenBases", 0)
        self.walks = stat.get("baseOnBalls", 0)
        self.strikeouts = stat.get("strikeOuts", 0)
        self.avg = stat.get("avg", ".000")
        self.obp = stat.get("obp", ".000")
        self.slg = stat.get("slg", ".000")
        self.ops = stat.get("ops", ".000")

    def to_dict(self):
        return {
            "season": self.season,
            "team_name": self.team_name,
            "games_played": self.games_played,
            "at_bats": self.at_bats,
            "plate_appearances": self.plate_appearances,
            "runs": self.runs,
            "hits": self.hits,
            "doubles": self.doubles,
            "triples": self.triples,
            "home_runs": self.home_runs,
            "rbi": self.rbi,
            "stolen_bases": self.stolen_bases,
            "walks": self.walks,
            "strikeouts": self.strikeouts,
            "avg": self.avg,
            "obp": self.obp,
            "slg": self.slg,
            "ops": self.ops,
        }


class PitchingStats:
    """Season pitching statistics."""

    def __init__(self, data):
        stat = data.get("stat", {})
        self.season = data.get("season", "")
        self.team_name = data.get("team", {}).get("name", "")
        self.games_played = stat.get("gamesPlayed", 0)
        self.games_started = stat.get("gamesStarted", 0)
        self.wins = stat.get("wins", 0)
        self.losses = stat.get("losses", 0)
        self.era = stat.get("era", "0.00")
        self.innings_pitched = stat.get("inningsPitched", "0.0")
        self.hits = stat.get("hits", 0)
        self.runs = stat.get("runs", 0)
        self.earned_runs = stat.get("earnedRuns", 0)
        self.home_runs = stat.get("homeRuns", 0)
        self.strikeouts = stat.get("strikeOuts", 0)
        self.walks = stat.get("baseOnBalls", 0)
        self.saves = stat.get("saves", 0)
        self.holds = stat.get("holds", 0)
        self.whip = stat.get("whip", "0.00")
        self.strikeouts_per_9 = stat.get("strikeoutsPer9Inn", "0.00")
        self.walks_per_9 = stat.get("walksPer9Inn", "0.00")

    def to_dict(self):
        return {
            "season": self.season,
            "team_name": self.team_name,
            "games_played": self.games_played,
            "games_started": self.games_started,
            "wins": self.wins,
            "losses": self.losses,
            "era": self.era,
            "innings_pitched": self.innings_pitched,
            "hits": self.hits,
            "runs": self.runs,
            "earned_runs": self.earned_runs,
            "home_runs": self.home_runs,
            "strikeouts": self.strikeouts,
            "walks": self.walks,
            "saves": self.saves,
            "holds": self.holds,
            "whip": self.whip,
            "strikeouts_per_9": self.strikeouts_per_9,
            "walks_per_9": self.walks_per_9,
        }


class PlayerStats:
    """Container for player info and season stats."""

    def __init__(self, player, batting=None, pitching=None):
        self.player = player
        self.batting = batting
        self.pitching = pitching

    def to_dict(self):
        result = {"player": self.player.to_dict()}
        result["batting"] = self.batting.to_dict() if self.batting else None
        result["pitching"] = self.pitching.to_dict() if self.pitching else None
        return result


# ---------------------------------------------------------------------------
# API functions
# ---------------------------------------------------------------------------

def fetch_schedule(date_str, end_date_str=None):
    """Fetch the game schedule. Returns list of GameSummary.

    Args:
        date_str: Start date in MM/DD/YYYY format.
        end_date_str: Optional end date in MM/DD/YYYY format for a range.
    """
    if end_date_str:
        url = f"{SCHEDULE_URL}?sportId=1&startDate={date_str}&endDate={end_date_str}"
    else:
        url = f"{SCHEDULE_URL}?sportId=1&date={date_str}"
    data = _fetch_json(url)
    if data is None:
        return []

    games = []
    for date_entry in data.get("dates", []):
        date_label = date_entry.get("date", "")
        for game_node in date_entry.get("games", []):
            summary = GameSummary(game_node)
            summary.date_label = date_label
            games.append(summary)
    return games


def fetch_live_game(game_pk):
    """Fetch full live data for a game. Returns GameStatus or None."""
    url = LIVE_FEED_URL.format(game_pk=game_pk)
    data = _fetch_json(url)
    if data is None:
        return None
    return GameStatus(game_pk, data)


def lookup_team(query):
    """Look up a team by abbreviation or partial name (case-insensitive).

    Returns (abbreviation, team_info) or (None, None) if not found.
    """
    query_upper = query.strip().upper()

    # Exact abbreviation match
    if query_upper in MLB_TEAMS:
        return query_upper, MLB_TEAMS[query_upper]

    # Partial name match
    query_lower = query.strip().lower()
    for abbr, info in MLB_TEAMS.items():
        if query_lower in info["name"].lower():
            return abbr, info

    return None, None


def search_players(name, team_abbr=None):
    """Search for active MLB players by name.

    Args:
        name: Player name (or partial name) to search for.
        team_abbr: Optional team abbreviation to filter results.

    Returns list of PlayerInfo.
    """
    url = f"{PLAYER_SEARCH_URL}?names={quote(name)}&hydrate=currentTeam"
    data = _fetch_json(url)
    if data is None:
        return []

    players = []
    for row in data.get("people", []):
        if not row.get("active", False):
            continue
        player = PlayerInfo(row)
        if team_abbr and player.team_abbreviation != team_abbr.upper():
            continue
        players.append(player)
    return players


def fetch_player_stats(player_id, season=None):
    """Fetch player info and season stats.

    Args:
        player_id: MLB player ID.
        season: Year (int or str). Defaults to current year.

    Returns PlayerStats or None.
    """
    if season is None:
        season = datetime.now().year

    # Fetch player info
    info_url = f"{PLAYER_URL.format(player_id=player_id)}?hydrate=currentTeam"
    info_data = _fetch_json(info_url)
    if info_data is None:
        return None
    people = info_data.get("people", [])
    if not people:
        return None
    player = PlayerInfo(people[0])

    # Fetch stats (hitting + pitching in one call)
    stats_url = (
        f"{PLAYER_STATS_URL.format(player_id=player_id)}"
        f"?stats=season&season={season}&group=hitting,pitching"
    )
    stats_data = _fetch_json(stats_url)

    batting = None
    pitching = None
    if stats_data:
        for group in stats_data.get("stats", []):
            group_name = group.get("group", {}).get("displayName", "")
            splits = group.get("splits", [])
            if not splits:
                continue
            if group_name == "hitting":
                batting = BattingStats(splits[-1])
            elif group_name == "pitching":
                pitching = PitchingStats(splits[-1])

    return PlayerStats(player, batting, pitching)
```

