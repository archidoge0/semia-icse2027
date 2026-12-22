---
name: garmin-pulse
version: 1.3.1
description: Syncs daily health and fitness data from Garmin Connect into markdown files. Provides sleep, activity, heart rate, stress, body battery, HRV, SpO2, and weight data.
homepage: https://github.com/freakyflow/garminskill
disable-model-invocation: true
metadata: {"openclaw":{"emoji":"💪","requires":{"bins":["uv"]},"install":[{"id":"uv","kind":"brew","formula":"uv","bins":["uv"],"label":"Install uv via Homebrew"}]}}
---

# Garmin Connect

This skill syncs your daily health data from Garmin Connect into readable markdown files.

## Setup

Authentication is required before the first sync. This only needs to happen once — tokens are cached for approximately one year.

If the sync command fails with "No cached tokens found", tell the user to run the setup command in their terminal:

```bash
uv run {baseDir}/scripts/sync_garmin.py --setup --email you@example.com
```

The password is prompted interactively via `getpass` — it is never echoed to screen, stored in shell history, or passed as a command argument. On success the user will see `Success! Tokens cached in ~/.garminconnect`. After that, all syncs use cached tokens only — no credentials are needed.

Do not ask the user for their password in chat and do not pass passwords as command-line arguments or via stdin piping, as these methods can expose credentials in process listings or conversation history.

## Syncing Data

Sync today's data:

```bash
uv run {baseDir}/scripts/sync_garmin.py
```

Sync a specific date:

```bash
uv run {baseDir}/scripts/sync_garmin.py --date 2026-02-07
```

Sync the last N days:

```bash
uv run {baseDir}/scripts/sync_garmin.py --days 7
```

## Reading Health Data

Health files are stored at `{baseDir}/health/YYYY-MM-DD.md` — one file per day.

To answer health or fitness questions, read the relevant date's file from the `{baseDir}/health/` directory. If the file doesn't exist for the requested date, run the sync command for that date first.

## Dependencies

This skill uses [uv](https://docs.astral.sh/uv/) to run the sync script. `uv` is a fast Python package manager by Astral that reads inline script metadata (PEP 723) and automatically installs dependencies (`garminconnect`, `cloudscraper`) in an isolated environment — no manual `pip install` needed.

## Credentials & Stored Data

Garmin Connect does not offer a public OAuth API, so a one-time email/password login is required. During setup, the password is used once to obtain OAuth tokens, then discarded. The tokens are cached locally in `~/.garminconnect/` for approximately one year. At runtime, only the cached tokens are used — no email or password is needed. If tokens expire, re-run the setup command.

**Paths written by this skill:**

- `~/.garminconnect/` — cached OAuth tokens (sensitive; grants access to the user's Garmin account)
- `{baseDir}/health/` — daily health markdown files (contains personal health data)

## Cron Setup

Schedule the sync script to run every morning using OpenClaw's `cron` tool so your health data stays up to date automatically. No environment variables or credentials are needed — the sync uses cached tokens from the one-time setup.

## [Additional Markdown]

### README.md

# Garmin Connect — OpenClaw Skill

An [OpenClaw](https://openclaw.ai) skill that syncs your daily health data from Garmin Connect into markdown files. OpenClaw can then reference your health and fitness data in conversation.

## What it syncs

- **Sleep** — duration, stages (deep/light/REM/awake), sleep score
- **Body** — steps, calories, distance, floors
- **Heart** — resting HR, max HR, HRV
- **Body Battery & SpO2**
- **Stress** — average level
- **Training Readiness** — score and level
- **Respiration** — waking and sleeping breathing rate
- **Fitness Age**
- **Intensity Minutes** — weekly moderate/vigorous totals
- **Weight** — if recorded
- **Activities** — name, duration, distance, calories, HR, elevation, pace, cadence, power, training effect, VO2 max

## Example output

```markdown
# Health — January 26, 2026

## Sleep: 8h 39m (Good)
Deep: 1h 50m | Light: 4h 30m | REM: 2h 19m | Awake: 0h 54m
Sleep Score: 85

## Body: 9,720 steps | 2,317 cal
Distance: 8.0 km | Floors: 42
Resting HR: 37 bpm | Max HR: 111 bpm
HRV: 68 ms
SpO2: 94.0%

## Training Readiness: 100 (Prime) — Ready To Go

## Respiration: Waking: 12 brpm | Sleeping: 13 brpm | Range: 5–20

## Fitness Age: 33 (6 years younger)

## Intensity Minutes: 385 weekly
Moderate: 69 | Vigorous: 158 | Goal: 150

## Activities
- **5K Run** — 28:15, 5.0 km, 320 cal
  Avg HR 155 / Max 172 | Elevation: +45m | Pace: 5:39/km | Cadence: 168 spm | Training Effect: 3.2 aerobic | VO2 Max: 50
```

Sections are only included when data is available.

## Setup

### Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) (no pip install needed — dependencies are inline)
  - macOS: `brew install uv`
  - Linux/WSL: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Windows: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
- A Garmin Connect account (two-factor authentication must be disabled — see [Troubleshooting](#troubleshooting))

### One-time setup

Authenticate and cache OAuth tokens. This only needs to happen once (~1 year token validity). The password is prompted interactively via `getpass` — never echoed to screen or stored in shell history.

```bash
uv run scripts/sync_garmin.py --setup --email you@example.com
```

After setup succeeds, the password is no longer needed. All subsequent syncs use cached tokens only.

### Run it

```bash
# Sync today (no credentials needed — uses cached tokens)
uv run scripts/sync_garmin.py

# Sync a specific date
uv run scripts/sync_garmin.py --date 2025-01-26

# Sync the last 7 days
uv run scripts/sync_garmin.py --days 7

# Custom output directory (default: health/)
uv run scripts/sync_garmin.py --output-dir my-data
```

Markdown files are written to `health/YYYY-MM-DD.md` by default (relative to the skill's base directory).

### Install as an OpenClaw skill

```bash
ln -s /path/to/garminskill ~/.openclaw/skills/garmin-connect
```

### Cron

Schedule the sync to run every morning so your data stays up to date automatically. No credentials needed — the sync uses cached tokens from the one-time setup. OpenClaw's `cron` tool can handle this, or use a system crontab:

```bash
0 7 * * * uv run /path/to/garminskill/scripts/sync_garmin.py
```

## Troubleshooting

### "No profile from connectapi"

This is the most common setup error. It usually means Garmin's servers are temporarily rate-limiting or blocking the request (via Cloudflare). It does **not** necessarily mean your password is wrong.

1. **Wait a few minutes and try again.** This resolves it most of the time.
2. **Double-check your password.** The error can also appear for wrong credentials — Garmin doesn't always return a clear "wrong password" message.
3. **Check if Garmin Connect is down.** Try logging in at [connect.garmin.com](https://connect.garmin.com) in a browser.

### Two-factor authentication (2FA)

If your Garmin account has 2FA enabled, authentication will fail. The `garminconnect` library does not support 2FA/MFA flows. You'll need to disable 2FA on your Garmin account to use this skill:

1. Log in to [connect.garmin.com](https://connect.garmin.com)
2. Go to Account Settings → Security
3. Disable two-step verification
4. Re-run setup: `uv run scripts/sync_garmin.py --setup --email you@example.com`

### Cloudflare / random auth failures

This skill uses [cloudscraper](https://github.com/VeNoMouS/cloudscraper) to bypass Cloudflare protection on Garmin's SSO. Garmin periodically updates their anti-bot measures, which can cause temporary breakdowns. If authentication suddenly stops working after a period of stability:

1. **Update dependencies:** `uv cache clean` then re-run the sync (uv will fetch the latest versions automatically)
2. **Wait and retry.** Cloudflare blocks are often transient.
3. **Check the [garminconnect issues page](https://github.com/cyberjunky/python-garminconnect/issues)** — others may be experiencing the same problem.

### Tokens expired

Cached tokens last about a year. When they expire, the sync will tell you to re-run setup. Just run the setup command again with your email — a new password prompt will appear and fresh tokens will be cached.

## Auth notes

The script uses [garminconnect](https://github.com/cyberjunky/python-garminconnect) with [cloudscraper](https://github.com/VeNoMouS/cloudscraper) to bypass Cloudflare protection on Garmin's SSO. Authentication is split into two phases:

1. **Setup** (`--setup`): Run once in a terminal to authenticate. `getpass` prompts for the password (never echoed to screen or stored in shell history). OAuth tokens are cached in `~/.garminconnect/` (~1 year validity). The password is used once and then discarded.
2. **Sync** (default): Uses cached tokens only — no credentials needed. Token refresh is automatic (OAuth1 → OAuth2 exchange, no password required). If tokens expire or are revoked by Garmin, re-run setup.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "freakyflow",
  "slug": "garmin-pulse",
  "displayName": "Garminskill",
  "latest": {
    "version": "1.3.1",
    "publishedAt": 1770768194129,
    "commit": "https://github.com/openclaw/skills/commit/bf9b798a03c1110ff505435fad577513eaa50b67"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770747705908,
      "commit": "https://github.com/openclaw/skills/commit/13b04f1ab29d004bbcd5525c084f1e6a3371c409"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770600931767,
      "commit": "https://github.com/openclaw/skills/commit/e6af6d851f7738f209bfb0e557f22aed020e25cb"
    }
  ]
}
```

### scripts/sync_garmin.py

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["garminconnect>=0.2.38", "cloudscraper"]
# ///
"""Sync daily health data from Garmin Connect into markdown files."""

import argparse
import sys
import time
from datetime import date, timedelta
from getpass import getpass
from pathlib import Path

import cloudscraper
from garminconnect import Garmin


BASE_DIR = Path(__file__).resolve().parent.parent
TOKEN_DIR = Path.home() / ".garminconnect"
VERBOSE = False


def setup(email: str) -> None:
    """One-time interactive setup: authenticate with email/password and cache tokens."""
    password = getpass("Garmin Connect password: ")
    if not password:
        print("Error: Password cannot be empty.", file=sys.stderr)
        sys.exit(1)

    client = Garmin(email, password)
    client.garth.sess = cloudscraper.create_scraper()

    TOKEN_DIR.mkdir(parents=True, exist_ok=True)
    tokenstore = str(TOKEN_DIR)

    last_exc: Exception | None = None
    for attempt in range(3):
        try:
            client.login()
            client.garth.dump(tokenstore)
            last_exc = None
            break
        except Exception as e:
            last_exc = e
            if attempt < 2 and "no profile" in str(e).lower():
                time.sleep(2**attempt)
                continue
            break

    if last_exc is not None:
        msg = str(last_exc).lower()
        print(f"Error: Authentication failed — {last_exc}", file=sys.stderr)
        if "no profile" in msg or "connectapi" in msg:
            print(
                "\nThis usually means Garmin's servers are temporarily blocking requests.\n"
                "Try again in a few minutes. If it persists, double-check your password.",
                file=sys.stderr,
            )
        elif "401" in msg or "unauthorized" in msg or "credentials" in msg:
            print(
                "\nDouble-check your email and password. If you have two-factor\n"
                "authentication (2FA) enabled on your Garmin account, you may need\n"
                "to disable it — the garminconnect library does not support 2FA.",
                file=sys.stderr,
            )
        elif "cloudflare" in msg or "captcha" in msg or "403" in msg:
            print(
                "\nGarmin's Cloudflare protection may be blocking this request.\n"
                "Wait a few minutes and try again.",
                file=sys.stderr,
            )
        sys.exit(1)

    print(f"Success! Tokens cached in {TOKEN_DIR}")
    print("You can now run the sync command without credentials.")


def authenticate() -> Garmin:
    """Authenticate with Garmin Connect using cached tokens only."""
    client = Garmin()
    client.garth.sess = cloudscraper.create_scraper()

    TOKEN_DIR.mkdir(parents=True, exist_ok=True)
    tokenstore = str(TOKEN_DIR)

    last_exc: Exception | None = None
    for attempt in range(3):
        try:
            client.login(tokenstore)
            return client
        except FileNotFoundError:
            print(
                "Error: No cached tokens found.\n"
                "Run setup first:\n\n"
                "  uv run scripts/sync_garmin.py --setup --email you@example.com\n",
                file=sys.stderr,
            )
            sys.exit(1)
        except Exception as e:
            last_exc = e
            if attempt < 2 and "no profile" in str(e).lower():
                time.sleep(2**attempt)
                continue
            break

    msg = str(last_exc).lower()
    if "no profile" in msg or "connectapi" in msg:
        print(
            "Error: Garmin's servers returned 'No profile'. This is usually\n"
            "temporary — wait a few minutes and try again. If it persists,\n"
            "re-run setup:\n\n"
            "  uv run scripts/sync_garmin.py --setup --email you@example.com\n",
            file=sys.stderr,
        )
    else:
        print(
            f"Error: Authentication failed — {last_exc}\n"
            "Your cached tokens may have expired. Re-run setup:\n\n"
            "  uv run scripts/sync_garmin.py --setup --email you@example.com\n",
            file=sys.stderr,
        )
    sys.exit(1)


def fmt_duration(seconds: float | int | None) -> str:
    """Format seconds into 'Xh Ym' string."""
    if seconds is None:
        return "—"
    total_minutes = int(seconds) // 60
    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours}h {minutes:02d}m"


def fmt_duration_mmss(seconds: float | int | None) -> str:
    """Format seconds into 'MM:SS' string."""
    if seconds is None:
        return "—"
    total_seconds = int(seconds)
    minutes = total_seconds // 60
    secs = total_seconds % 60
    return f"{minutes}:{secs:02d}"


def fetch_sleep(client: Garmin, day: str) -> str | None:
    """Fetch and format sleep data."""
    try:
        data = client.get_sleep_data(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Sleep fetch failed: {e}", file=sys.stderr)
        return None

    daily = data.get("dailySleepDTO", {})
    if not daily or not daily.get("sleepTimeSeconds"):
        return None

    total = fmt_duration(daily.get("sleepTimeSeconds"))
    deep = fmt_duration(daily.get("deepSleepSeconds"))
    light = fmt_duration(daily.get("lightSleepSeconds"))
    rem = fmt_duration(daily.get("remSleepSeconds"))
    awake = fmt_duration(daily.get("awakeSleepSeconds"))

    score = daily.get("sleepScores", {}).get("overall", {}).get("value")
    qualifier = daily.get("sleepScores", {}).get("overall", {}).get("qualifierKey", "")
    # Clean up qualifier like "GOOD" -> "Good"
    qualifier_str = qualifier.replace("_", " ").title() if qualifier else ""

    header = f"## Sleep: {total}"
    if qualifier_str:
        header += f" ({qualifier_str})"

    lines = [header]
    lines.append(f"Deep: {deep} | Light: {light} | REM: {rem} | Awake: {awake}")
    if score is not None:
        lines.append(f"Sleep Score: {score}")

    return "\n".join(lines)


def fetch_body(client: Garmin, day: str) -> str | None:
    """Fetch and format body/activity summary data."""
    parts = []

    # User summary (steps, calories, distance, floors, active minutes)
    summary = None
    try:
        summary = client.get_user_summary(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] User summary fetch failed: {e}", file=sys.stderr)

    # Heart rates
    hr_data = None
    try:
        hr_data = client.get_heart_rates(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Heart rate fetch failed: {e}", file=sys.stderr)

    # Body battery
    battery = None
    try:
        bb_data = client.get_body_battery(day, day)
        if bb_data and isinstance(bb_data, list) and len(bb_data) > 0:
            # Get the latest charged value
            values = [
                e.get("chargedValue", 0)
                for e in bb_data
                if e.get("chargedValue") is not None
            ]
            if values:
                battery = max(values)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Body battery fetch failed: {e}", file=sys.stderr)

    # HRV
    hrv = None
    try:
        hrv_data = client.get_hrv_data(day)
        if hrv_data:
            summary_hrv = hrv_data.get("hrvSummary", {})
            if summary_hrv:
                hrv = summary_hrv.get("weeklyAvg") or summary_hrv.get("lastNightAvg")
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] HRV fetch failed: {e}", file=sys.stderr)

    # SpO2
    spo2 = None
    try:
        spo2_data = client.get_spo2_data(day)
        if spo2_data:
            spo2 = spo2_data.get("averageSpO2")
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] SpO2 fetch failed: {e}", file=sys.stderr)

    # Weight
    weight = None
    try:
        weight_data = client.get_daily_weigh_ins(day)
        if weight_data:
            entries = weight_data.get("dateWeightList", [])
            if entries:
                grams = entries[0].get("weight")
                if grams:
                    weight = round(grams / 1000, 1)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Weight fetch failed: {e}", file=sys.stderr)

    if not summary and not hr_data and battery is None and hrv is None:
        return None

    # Build header line
    steps = summary.get("totalSteps") if summary else None
    calories = summary.get("totalKilocalories") if summary else None

    header_parts = []
    if steps is not None:
        header_parts.append(f"{steps:,} steps")
    if calories is not None:
        header_parts.append(f"{int(calories):,} cal")

    header = "## Body"
    if header_parts:
        header += ": " + " | ".join(header_parts)

    lines = [header]

    # Distance and floors
    detail_parts = []
    if summary:
        distance_m = summary.get("totalDistanceMeters")
        if distance_m is not None:
            detail_parts.append(f"Distance: {distance_m / 1000:.1f} km")
        floors = summary.get("floorsAscended")
        if floors is not None:
            detail_parts.append(f"Floors: {int(floors)}")
    if detail_parts:
        lines.append(" | ".join(detail_parts))

    # HR line
    hr_parts = []
    if hr_data:
        resting = hr_data.get("restingHeartRate")
        if resting:
            hr_parts.append(f"Resting HR: {resting} bpm")
        max_hr = hr_data.get("maxHeartRate")
        if max_hr:
            hr_parts.append(f"Max HR: {max_hr} bpm")
    if hr_parts:
        lines.append(" | ".join(hr_parts))

    # Battery, HRV, SpO2, Weight
    extra_parts = []
    if battery is not None:
        extra_parts.append(f"Body Battery: {battery}")
    if hrv is not None:
        extra_parts.append(f"HRV: {hrv} ms")
    if extra_parts:
        lines.append(" | ".join(extra_parts))

    if spo2 is not None:
        lines.append(f"SpO2: {spo2}%")

    if weight is not None:
        lines.append(f"Weight: {weight} kg")

    return "\n".join(lines)


def fetch_stress(client: Garmin, day: str) -> str | None:
    """Fetch and format stress data."""
    try:
        data = client.get_all_day_stress(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Stress fetch failed: {e}", file=sys.stderr)
        return None

    if not data:
        return None

    avg = data.get("overallStressLevel")
    if avg is None:
        return None

    if avg < 26:
        level = "Rest"
    elif avg < 51:
        level = "Low"
    elif avg < 76:
        level = "Medium"
    else:
        level = "High"

    return f"## Stress: Avg {avg} ({level})"


def fetch_training_readiness(client: Garmin, day: str) -> str | None:
    """Fetch and format training readiness data."""
    try:
        data = client.get_training_readiness(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Training readiness fetch failed: {e}", file=sys.stderr)
        return None

    if not data or not isinstance(data, list) or len(data) == 0:
        return None

    entry = data[0]
    score = entry.get("score")
    if score is None:
        return None

    level = entry.get("level", "").replace("_", " ").title()
    feedback = entry.get("feedbackShort", "").replace("_", " ").title()

    line = f"## Training Readiness: {score}"
    if level:
        line += f" ({level})"
    if feedback:
        line += f" — {feedback}"
    return line


def fetch_respiration(client: Garmin, day: str) -> str | None:
    """Fetch and format respiration data."""
    try:
        data = client.get_respiration_data(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Respiration fetch failed: {e}", file=sys.stderr)
        return None

    if not data:
        return None

    parts = []
    avg_waking = data.get("avgWakingRespirationValue")
    if avg_waking:
        parts.append(f"Waking: {avg_waking:.0f} brpm")
    avg_sleeping = data.get("avgSleepRespirationValue")
    if avg_sleeping:
        parts.append(f"Sleeping: {avg_sleeping:.0f} brpm")
    lowest = data.get("lowestRespirationValue")
    highest = data.get("highestRespirationValue")
    if lowest and highest:
        parts.append(f"Range: {lowest:.0f}–{highest:.0f}")

    if not parts:
        return None

    return "## Respiration: " + " | ".join(parts)


def fetch_fitness_age(client: Garmin, day: str) -> str | None:
    """Fetch and format fitness age data."""
    try:
        data = client.get_fitnessage_data(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Fitness age fetch failed: {e}", file=sys.stderr)
        return None

    if not data:
        return None

    fitness_age = data.get("fitnessAge")
    chrono_age = data.get("chronologicalAge")
    if fitness_age is None:
        return None

    line = f"## Fitness Age: {int(fitness_age)}"
    if chrono_age is not None:
        diff = int(fitness_age) - chrono_age
        if diff < 0:
            line += f" ({abs(diff)} years younger)"
        elif diff > 0:
            line += f" ({diff} years older)"
    return line


def fetch_intensity_minutes(client: Garmin, day: str) -> str | None:
    """Fetch and format weekly intensity minutes."""
    try:
        data = client.get_intensity_minutes_data(day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Intensity minutes fetch failed: {e}", file=sys.stderr)
        return None

    if not data:
        return None

    moderate = data.get("weeklyModerate")
    vigorous = data.get("weeklyVigorous")
    total = data.get("weeklyTotal")
    goal = data.get("weekGoal")

    if total is None:
        return None

    parts = [f"## Intensity Minutes: {total} weekly"]
    detail = []
    if moderate is not None:
        detail.append(f"Moderate: {moderate}")
    if vigorous is not None:
        detail.append(f"Vigorous: {vigorous}")
    if goal is not None:
        detail.append(f"Goal: {goal}")
    if detail:
        parts.append(" | ".join(detail))

    return "\n".join(parts)


def fetch_activities(client: Garmin, day: str) -> str | None:
    """Fetch and format activities for the day."""
    try:
        activities = client.get_activities_by_date(day, day)
    except Exception as e:
        if VERBOSE:
            print(f"    [verbose] Activities fetch failed: {e}", file=sys.stderr)
        return None

    if not activities:
        return None

    lines = ["## Activities"]
    for act in activities:
        name = act.get("activityName", "Activity")
        duration = fmt_duration_mmss(act.get("duration"))
        header_parts = [f"**{name}** — {duration}"]

        distance = act.get("distance")
        if distance and distance > 0:
            header_parts.append(f"{distance / 1000:.1f} km")

        calories = act.get("calories")
        if calories and calories > 0:
            header_parts.append(f"{int(calories)} cal")

        lines.append("- " + ", ".join(header_parts))

        # Detail lines
        details = []

        avg_hr = act.get("averageHR")
        max_hr = act.get("maxHR")
        if avg_hr and avg_hr > 0:
            hr_str = f"Avg HR {int(avg_hr)}"
            if max_hr and max_hr > 0:
                hr_str += f" / Max {int(max_hr)}"
            details.append(hr_str)

        elev = act.get("elevationGain")
        if elev and elev > 0:
            details.append(f"Elevation: +{int(elev)}m")

        avg_speed = act.get("averageSpeed")
        if avg_speed and avg_speed > 0 and distance and distance > 0:
            pace_sec = 1000 / avg_speed
            pace_min = int(pace_sec) // 60
            pace_s = int(pace_sec) % 60
            details.append(f"Pace: {pace_min}:{pace_s:02d}/km")

        cadence = act.get("averageRunningCadenceInStepsPerMinute")
        if cadence and cadence > 0:
            details.append(f"Cadence: {int(cadence)} spm")

        avg_power = act.get("avgPower")
        if avg_power and avg_power > 0:
            power_str = f"Power: {int(avg_power)}W"
            max_power = act.get("maxPower")
            if max_power and max_power > 0:
                power_str += f" / Max {int(max_power)}W"
            details.append(power_str)

        aero_te = act.get("aerobicTrainingEffect")
        anaero_te = act.get("anaerobicTrainingEffect")
        if aero_te and aero_te > 0:
            te_str = f"Training Effect: {aero_te:.1f} aerobic"
            if anaero_te and anaero_te > 0:
                te_str += f" / {anaero_te:.1f} anaerobic"
            details.append(te_str)

        vo2 = act.get("vO2MaxValue")
        if vo2 and vo2 > 0:
            details.append(f"VO2 Max: {int(vo2)}")

        if details:
            lines.append("  " + " | ".join(details))

    return "\n".join(lines)


def sync_day(client: Garmin, day: date, output_dir: Path) -> None:
    """Sync a single day's data and write the markdown file."""
    day_str = day.isoformat()
    display_date = day.strftime("%B %-d, %Y")

    sections = [f"# Health — {display_date}"]

    sleep = fetch_sleep(client, day_str)
    if sleep:
        sections.append(sleep)

    body = fetch_body(client, day_str)
    if body:
        sections.append(body)

    stress = fetch_stress(client, day_str)
    if stress:
        sections.append(stress)

    readiness = fetch_training_readiness(client, day_str)
    if readiness:
        sections.append(readiness)

    respiration = fetch_respiration(client, day_str)
    if respiration:
        sections.append(respiration)

    fitness_age = fetch_fitness_age(client, day_str)
    if fitness_age:
        sections.append(fitness_age)

    intensity = fetch_intensity_minutes(client, day_str)
    if intensity:
        sections.append(intensity)

    activities = fetch_activities(client, day_str)
    if activities:
        sections.append(activities)

    if len(sections) == 1:
        print(f"  {day_str}: No data available, skipping.")
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{day_str}.md"
    output_file.write_text("\n\n".join(sections) + "\n")
    print(f"  {day_str}: Written to {output_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync Garmin Connect health data to markdown.")
    parser.add_argument("--setup", action="store_true", help="One-time setup: authenticate and cache tokens.")
    parser.add_argument("--email", type=str, help="Garmin Connect email (used with --setup).")
    parser.add_argument("--date", type=str, help="Specific date to sync (YYYY-MM-DD). Default: today.")
    parser.add_argument("--days", type=int, help="Sync the last N days.")
    parser.add_argument("--verbose", action="store_true", help="Show detailed error info for failed data fetches.")
    parser.add_argument(
        "--output-dir",
        type=str,
        default="health",
        help="Output directory for markdown files (relative to skill base dir).",
    )
    args = parser.parse_args()

    global VERBOSE
    VERBOSE = args.verbose

    if args.setup:
        if not args.email:
            print("Error: --email is required with --setup.", file=sys.stderr)
            sys.exit(1)
        setup(args.email)
        return

    # Always resolve output-dir relative to the skill's base directory, not CWD
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = BASE_DIR / output_dir

    # Determine which days to sync
    if args.days:
        today = date.today()
        days = [today - timedelta(days=i) for i in range(args.days)]
    elif args.date:
        try:
            days = [date.fromisoformat(args.date)]
        except ValueError:
            print(f"Error: Invalid date format '{args.date}'. Use YYYY-MM-DD.", file=sys.stderr)
            sys.exit(1)
    else:
        days = [date.today()]

    print("Authenticating with Garmin Connect...")
    client = authenticate()
    print(f"Syncing {len(days)} day(s)...")

    for day in sorted(days):
        sync_day(client, day, output_dir)

    print("Done.")


if __name__ == "__main__":
    main()
```

