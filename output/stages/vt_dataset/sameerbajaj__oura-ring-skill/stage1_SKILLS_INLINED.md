---
name: oura-ring
description: Fetch Oura Ring readiness/sleep + 7-day readiness trends via Oura Cloud API V2, and generate a Morning Readiness Brief.
---

# Oura Ring (V1)

This skill provides a small, public-facing reference implementation for pulling **Readiness**, **Sleep**, and **7-day Readiness trends** from the **Oura V2 API** (`/v2/usercollection/*`).

## Quick Reference

- CLI (raw data):
  - `python3 skills/oura-ring/cli.py --format json --pretty readiness`
  - `python3 skills/oura-ring/cli.py --format json --pretty sleep`
  - `python3 skills/oura-ring/cli.py --format json --pretty trends`
  - `python3 skills/oura-ring/cli.py --format json --pretty resilience`
  - `python3 skills/oura-ring/cli.py --format json --pretty stress`

- Morning brief (formatted):
  - `./skills/oura-ring/scripts/morning_brief.sh`

## Features

- **Morning Readiness Brief**: Tactical recommendation based on latest scores.
- **Trend Analysis**: Insights on score changes over the last 7 days.
- **Resilience Tracking**: Real-time capacity mapping for stress management.

## Setup

### 1) Install dependencies (recommended: venv)

macOS/Homebrew Python often blocks system-wide `pip install` (PEP 668), so use a virtualenv:

```bash
python3 -m venv skills/oura-ring/.venv
source skills/oura-ring/.venv/bin/activate
python -m pip install -r skills/oura-ring/requirements.txt
```

### 2) Create your `.env`

Create `skills/oura-ring/.env`:

```bash
cp skills/oura-ring/.env.example skills/oura-ring/.env
# then edit skills/oura-ring/.env
```

The CLI reads:
- `OURA_TOKEN` (required)
- `OURA_BASE_URL` (optional; defaults to `https://api.ouraring.com/v2/usercollection`)

## Getting an Oura token (OAuth2)

Oura V2 uses OAuth2 bearer tokens.

1. Create an Oura API application:
   - https://cloud.ouraring.com/oauth/applications
2. Set a Redirect URI (for local testing, something like `http://localhost:8080/callback`).
3. Open the authorization URL (replace `CLIENT_ID`, `REDIRECT_URI`, and `scope`):

```text
https://cloud.ouraring.com/oauth/authorize?response_type=code&client_id=CLIENT_ID&redirect_uri=REDIRECT_URI&scope=readiness%20sleep
```

4. After approving, you’ll be redirected to your Redirect URI with a `code=...` query parameter.
5. Exchange the code for an access token:

```bash
curl -X POST https://api.ouraring.com/oauth/token \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -d grant_type=authorization_code \
  -d client_id=CLIENT_ID \
  -d client_secret=CLIENT_SECRET \
  -d redirect_uri=REDIRECT_URI \
  -d code=AUTH_CODE
```

6. Put the returned `access_token` into `skills/oura-ring/.env` as `OURA_TOKEN=...`.

Notes:
- Access tokens can expire; you may need to refresh using the `refresh_token`.
- Do **not** commit your `.env` file.

## Usage

### Readiness

```bash
python3 skills/oura-ring/cli.py --env-file skills/oura-ring/.env --format json --pretty readiness
```

### Sleep

```bash
python3 skills/oura-ring/cli.py --env-file skills/oura-ring/.env --format json --pretty sleep
```

### Trends (last 7 days; paginated)

```bash
python3 skills/oura-ring/cli.py --env-file skills/oura-ring/.env --format json --pretty trends
```

## Wrapper: Morning Readiness Brief

```bash
./skills/oura-ring/scripts/morning_brief.sh
```

Override the env file location:

```bash
OURA_ENV_FILE=/path/to/.env ./skills/oura-ring/scripts/morning_brief.sh
```

Run in mock mode (no token):

```bash
OURA_MOCK=1 ./skills/oura-ring/scripts/morning_brief.sh
```

## Verification (no token required)

```bash
python3 skills/oura-ring/cli.py --mock readiness --format json
python3 skills/oura-ring/cli.py --mock sleep --format json
python3 skills/oura-ring/cli.py --mock trends --format json
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sameerbajaj",
  "slug": "oura-ring-skill",
  "displayName": "Oura Ring",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769460595121,
    "commit": "https://github.com/clawdbot/skills/commit/bd9e3e3f42cf30c43f0b093fb0f7dee0b0cb90a8"
  },
  "history": []
}
```

### cli.py

```python
#!/usr/bin/env python3
"""Oura Ring (V2 API) CLI.

Commands:
  - readiness: fetch most recent daily readiness
  - sleep:     fetch most recent daily sleep
  - trends:    fetch last 7 days of readiness (handles pagination)

Auth:
  Loads OURA_TOKEN from a .env file (python-dotenv) or from environment.

This is intended to be a small, public-facing reference implementation.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import sys
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

try:
    import requests  # type: ignore
except ModuleNotFoundError:  # Allows --mock usage without deps installed
    requests = None  # type: ignore

try:
    from dotenv import find_dotenv, load_dotenv  # type: ignore
except ModuleNotFoundError:  # Allows --mock usage without deps installed
    find_dotenv = None  # type: ignore
    load_dotenv = None  # type: ignore

DEFAULT_BASE_URL = "https://api.ouraring.com/v2/usercollection"


class OuraError(RuntimeError):
    pass


def _iso_date(d: _dt.date) -> str:
    return d.strftime("%Y-%m-%d")


def _today_local() -> _dt.date:
    return _dt.date.today()


def _truncate(s: str, n: int = 600) -> str:
    s = s or ""
    return s if len(s) <= n else (s[:n] + "…")


@dataclass
class OuraClient:
    token: str
    base_url: str = DEFAULT_BASE_URL
    timeout_s: float = 20.0
    max_retries: int = 3

    def __post_init__(self) -> None:
        if requests is None:
            raise OuraError(
                "Missing dependency 'requests'. Install requirements.txt (preferably in a venv)."
            )
        self._session = requests.Session()

    def get_json(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = self.base_url.rstrip("/") + "/" + path.lstrip("/")
        # Oura V2 sometimes uses different base paths for detailed data
        # If the path is 'sleep' or 'readiness' or 'heartrate', it might be at /v2/usercollection/
        # but let's check if we need to adjust based on the endpoint.
        headers = {"Authorization": f"Bearer {self.token}", "Accept": "application/json"}

        for attempt in range(self.max_retries + 1):
            try:
                resp = self._session.get(url, headers=headers, params=params, timeout=self.timeout_s)
            except requests.RequestException as e:
                if attempt < self.max_retries:
                    time.sleep(0.75 * (2**attempt))
                    continue
                raise OuraError(f"Request failed: {e}") from e

            if resp.status_code in (429, 500, 502, 503, 504) and attempt < self.max_retries:
                retry_after = resp.headers.get("Retry-After")
                if retry_after and retry_after.isdigit():
                    time.sleep(float(retry_after))
                else:
                    time.sleep(0.75 * (2**attempt))
                continue

            if not resp.ok:
                raise OuraError(f"HTTP {resp.status_code} calling {url}: {_truncate(resp.text)}")

            try:
                data = resp.json()
            except ValueError as e:
                raise OuraError(f"Non-JSON response from {url}: {_truncate(resp.text)}") from e

            if not isinstance(data, dict):
                raise OuraError(f"Unexpected response type from {url}: {type(data).__name__}")
            return data

        raise OuraError("Request failed after retries")


def _load_token(env_file: Optional[str]) -> Tuple[str, str]:
    """Returns (token, env_source)."""
    if load_dotenv is None or find_dotenv is None:
        raise OuraError(
            "Missing dependency 'python-dotenv'. Install requirements.txt (preferably in a venv)."
        )

    if env_file:
        load_dotenv(env_file, override=False)
        source = env_file
    else:
        dotenv_path = find_dotenv(usecwd=True)
        if dotenv_path:
            load_dotenv(dotenv_path, override=False)
            source = dotenv_path
        else:
            source = "environment"

    token = os.getenv("OURA_TOKEN", "").strip()
    if not token:
        token = os.getenv("OURA_PERSONAL_ACCESS_TOKEN", "").strip()

    if not token:
        raise OuraError(
            "Missing OURA_TOKEN. Put it in a .env file (recommended) or export it in your shell."
        )
    return token, source


def _paginate(client: OuraClient, endpoint: str, params: Dict[str, Any]) -> List[Dict[str, Any]]:
    items: List[Dict[str, Any]] = []
    next_token: Optional[str] = None

    while True:
        p = dict(params)
        if next_token:
            p["next_token"] = next_token

        payload = client.get_json(endpoint, params=p)
        batch = payload.get("data")
        if batch is None:
            batch = payload.get("items") or payload.get("records") or []

        if not isinstance(batch, list):
            raise OuraError(f"Unexpected pagination payload: 'data' is {type(batch).__name__}")

        items.extend([x for x in batch if isinstance(x, dict)])

        next_token = payload.get("next_token") or payload.get("nextToken")
        if not next_token:
            break

    return items


def _pick_latest_by_day(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not items:
        raise OuraError("No data returned for the requested date range.")

    def key(it: Dict[str, Any]) -> str:
        day = it.get("day") or it.get("date") or ""
        return str(day)

    return sorted(items, key=key)[-1]


def _mock_daily_readiness(today: _dt.date) -> Dict[str, Any]:
    day = _iso_date(today)
    return {
        "data": [
            {
                "day": day,
                "score": 85,
                "contributors": {
                    "sleep_balance": 82,
                    "hrv_balance": 79,
                    "resting_heart_rate": 88,
                    "activity_balance": 74,
                    "recovery_index": 80,
                },
            }
        ],
        "next_token": None,
    }


def _mock_daily_sleep(today: _dt.date) -> Dict[str, Any]:
    day = _iso_date(today)
    return {
        "data": [
            {
                "day": day,
                "score": 79,
                "total_sleep_duration": 7 * 3600 + 22 * 60,
                "contributors": {
                    "total_sleep": 78,
                    "deep_sleep": 72,
                    "rem_sleep": 76,
                    "sleep_efficiency": 81,
                    "latency": 70,
                },
            }
        ],
        "next_token": None,
    }


def _mock_trends(today: _dt.date) -> Dict[str, Any]:
    data = []
    for i in range(6, -1, -1):
        d = today - _dt.timedelta(days=i)
        data.append({"day": _iso_date(d), "score": 75 + (6 - i)})
    return {"data": data, "next_token": None}


def cmd_readiness(args: argparse.Namespace) -> Dict[str, Any]:
    today = _today_local()
    if args.mock:
        item = _pick_latest_by_day(_mock_daily_readiness(today)["data"])
        return {"type": "daily_readiness", "item": item, "source": "mock"}

    token, source = _load_token(args.env_file)
    base_url = args.base_url or os.getenv("OURA_BASE_URL") or DEFAULT_BASE_URL
    client = OuraClient(token=token, base_url=base_url, timeout_s=args.timeout)

    start = today - _dt.timedelta(days=args.lookback_days)
    items = _paginate(
        client, "daily_readiness", {"start_date": _iso_date(start), "end_date": _iso_date(today)}
    )
    item = _pick_latest_by_day(items)
    return {"type": "daily_readiness", "item": item, "source": source}


def cmd_sleep(args: argparse.Namespace) -> Dict[str, Any]:
    today = _today_local()
    if args.mock:
        item = _pick_latest_by_day(_mock_daily_sleep(today)["data"])
        return {"type": "daily_sleep", "item": item, "source": "mock"}

    token, source = _load_token(args.env_file)
    base_url = args.base_url or os.getenv("OURA_BASE_URL") or DEFAULT_BASE_URL
    client = OuraClient(token=token, base_url=base_url, timeout_s=args.timeout)

    start = today - _dt.timedelta(days=args.lookback_days)
    
    # 1. Fetch Summary (Score)
    items = _paginate(
        client, "daily_sleep", {"start_date": _iso_date(start), "end_date": _iso_date(today)}
    )
    summary = _pick_latest_by_day(items)
    
    # 2. Fetch Detailed (Duration, RHR, HRV)
    sessions = _paginate(
        client, "sleep", {"start_date": _iso_date(start), "end_date": _iso_date(today)}
    )
    detail = _pick_latest_by_day(sessions)
    
    return {"type": "daily_sleep", "item": summary, "detail": detail, "source": source}


def cmd_trends(args: argparse.Namespace) -> Dict[str, Any]:
    today = _today_local()
    start = today - _dt.timedelta(days=6)

    if args.mock:
        payload = _mock_trends(today)
        return {
            "type": "readiness_trends",
            "start_date": _iso_date(start),
            "end_date": _iso_date(today),
            "items": payload["data"],
            "source": "mock",
        }

    token, source = _load_token(args.env_file)
    base_url = args.base_url or os.getenv("OURA_BASE_URL") or DEFAULT_BASE_URL
    client = OuraClient(token=token, base_url=base_url, timeout_s=args.timeout)

    # 1. Readiness Scores
    items = _paginate(
        client, "daily_readiness", {"start_date": _iso_date(start), "end_date": _iso_date(today)}
    )
    items_sorted = sorted(items, key=lambda x: str(x.get("day") or x.get("date") or ""))

    # 2. Heart Rate / HRV Trend (from sleep sessions)
    sessions = _paginate(
        client, "sleep", {"start_date": _iso_date(start), "end_date": _iso_date(today)}
    )
    sessions_sorted = sorted(sessions, key=lambda x: str(x.get("day") or x.get("date") or ""))

    return {
        "type": "readiness_trends",
        "start_date": _iso_date(start),
        "end_date": _iso_date(today),
        "items": items_sorted,
        "sessions": sessions_sorted,
        "source": source,
    }


def cmd_resilience(args: argparse.Namespace) -> Dict[str, Any]:
    today = _today_local()
    if args.mock:
        return {"type": "daily_resilience", "item": {"day": _iso_date(today), "level": "EXTERNALLY_RECOVERED"}, "source": "mock"}

    token, source = _load_token(args.env_file)
    base_url = args.base_url or os.getenv("OURA_BASE_URL") or DEFAULT_BASE_URL
    client = OuraClient(token=token, base_url=base_url, timeout_s=args.timeout)

    start = today - _dt.timedelta(days=7)
    items = _paginate(client, "daily_resilience", {"start_date": _iso_date(start), "end_date": _iso_date(today)})
    item = _pick_latest_by_day(items)
    return {"type": "daily_resilience", "item": item, "source": source}


def cmd_stress(args: argparse.Namespace) -> Dict[str, Any]:
    today = _today_local()
    if args.mock:
        return {"type": "daily_stress", "item": {"day": _iso_date(today), "stress_high": 10}, "source": "mock"}

    token, source = _load_token(args.env_file)
    base_url = args.base_url or os.getenv("OURA_BASE_URL") or DEFAULT_BASE_URL
    client = OuraClient(token=token, base_url=base_url, timeout_s=args.timeout)

    start = today - _dt.timedelta(days=7)
    items = _paginate(client, "daily_stress", {"start_date": _iso_date(start), "end_date": _iso_date(today)})
    item = _pick_latest_by_day(items)
    return {"type": "daily_stress", "item": item, "source": source}


def _emit(payload: Dict[str, Any], fmt: str, pretty: bool) -> None:
    if fmt == "json":
        json.dump(payload, sys.stdout, indent=2 if pretty else None, sort_keys=pretty)
        sys.stdout.write("\n")
        return

    t = payload.get("type")
    if t == "daily_readiness":
        it = payload.get("item") or {}
        sys.stdout.write(f"{it.get('day','?')} readiness_score={it.get('score')}\n")
    elif t == "daily_sleep":
        it = payload.get("item") or {}
        dur = it.get("total_sleep_duration")
        if isinstance(dur, (int, float)):
            h = int(dur) // 3600
            m = (int(dur) % 3600) // 60
            dur_s = f"{h}h{m:02d}m"
        else:
            dur_s = "?"
        sys.stdout.write(
            f"{it.get('day','?')} sleep_score={it.get('score')} total_sleep={dur_s}\n"
        )
    elif t == "readiness_trends":
        for it in payload.get("items") or []:
            if isinstance(it, dict):
                sys.stdout.write(f"{it.get('day','?')} readiness_score={it.get('score')}\n")
    elif t == "daily_resilience":
        it = payload.get("item") or {}
        sys.stdout.write(f"{it.get('day','?')} resilience_level={it.get('level')}\n")
    elif t == "daily_stress":
        it = payload.get("item") or {}
        sys.stdout.write(f"{it.get('day','?')} stress_high={it.get('stress_high')} stress_score={it.get('stress_score')}\n")
    else:
        sys.stdout.write(str(payload) + "\n")


def build_parser() -> argparse.ArgumentParser:
    # Global flags must come before the subcommand (standard argparse behavior).
    p = argparse.ArgumentParser(prog="oura", description="Oura Ring V2 API CLI")
    p.add_argument(
        "--env-file",
        help="Path to .env file containing OURA_TOKEN (default: search parents for .env)",
        default=None,
    )
    p.add_argument(
        "--base-url",
        help=f"Override API base URL (default: {DEFAULT_BASE_URL})",
        default=None,
    )
    p.add_argument("--timeout", type=float, default=20.0, help="Request timeout in seconds")
    p.add_argument(
        "--format",
        choices=["json", "text"],
        default="text" if sys.stdout.isatty() else "json",
        help="Output format",
    )
    p.add_argument("--pretty", action="store_true", help="Pretty-print JSON output")
    p.add_argument("--mock", action="store_true", help="Emit example payloads (no network)")

    sub = p.add_subparsers(dest="command", required=True)

    pr = sub.add_parser("readiness", help="Fetch most recent daily readiness")
    pr.add_argument(
        "--lookback-days",
        type=int,
        default=14,
        help="How many days back to search to find the latest record",
    )
    pr.set_defaults(func=cmd_readiness)

    ps = sub.add_parser("sleep", help="Fetch most recent daily sleep")
    ps.add_argument(
        "--lookback-days",
        type=int,
        default=14,
        help="How many days back to search to find the latest record",
    )
    ps.set_defaults(func=cmd_sleep)

    pt = sub.add_parser("trends", help="Fetch last 7 days of readiness (paginated)")
    pt.set_defaults(func=cmd_trends)

    pre = sub.add_parser("resilience", help="Fetch latest daily resilience")
    pre.set_defaults(func=cmd_resilience)

    pst = sub.add_parser("stress", help="Fetch latest daily stress")
    pst.set_defaults(func=cmd_stress)

    return p


def main(argv: Optional[List[str]] = None) -> int:
    try:
        args = build_parser().parse_args(argv)
        payload = args.func(args)
        _emit(payload, fmt=args.format, pretty=bool(args.pretty))
        return 0
    except KeyboardInterrupt:
        return 130
    except OuraError as e:
        sys.stderr.write(f"Error: {e}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### probe_v2.py

```python
# /// script
# dependencies = [
#   "httpx",
#   "python-dotenv",
# ]
# ///
import os
import httpx
from dotenv import load_dotenv

load_dotenv("/Users/sameerbajaj/clawd/skills/oura-ring/.env")
token = os.getenv("OURA_PERSONAL_ACCESS_TOKEN")
base_url = "https://api.ouraring.com/v2/usercollection"
headers = {"Authorization": f"Bearer {token}"}

async def probe():
    async with httpx.AsyncClient() as client:
        # Check daily_sleep details
        r = await client.get(f"{base_url}/daily_sleep", headers=headers)
        print("Daily Sleep Sample:")
        print(r.json()['data'][-1] if 'data' in r.json() else "No data")
        
        # Check daily_readiness details
        r = await client.get(f"{base_url}/daily_readiness", headers=headers)
        print("\nDaily Readiness Sample:")
        print(r.json()['data'][-1] if 'data' in r.json() else "No data")

import asyncio
asyncio.run(probe())
```

### probe_v2_sessions.py

```python
# /// script
# dependencies = [
#   "httpx",
#   "python-dotenv",
# ]
# ///
import os
import httpx
from dotenv import load_dotenv

load_dotenv("/Users/sameerbajaj/clawd/skills/oura-ring/.env")
token = os.getenv("OURA_PERSONAL_ACCESS_TOKEN")
base_url = "https://api.ouraring.com/v2/usercollection"
headers = {"Authorization": f"Bearer {token}"}

async def probe():
    async with httpx.AsyncClient() as client:
        # Check 'sleep' (not daily_sleep)
        r = await client.get(f"{base_url}/sleep", headers=headers)
        print("Sleep Session Sample:")
        print(r.json()['data'][-1] if r.status_code == 200 and 'data' in r.json() else f"Error {r.status_code}")
        
        # Check 'readiness' (not daily_readiness)
        r = await client.get(f"{base_url}/readiness", headers=headers)
        print("\nReadiness Session Sample:")
        print(r.json()['data'][-1] if r.status_code == 200 and 'data' in r.json() else f"Error {r.status_code}")

import asyncio
asyncio.run(probe())
```

### requirements.txt

```text
requests>=2.31.0
python-dotenv>=1.0.0
```

### scripts/morning_brief.sh

```shell
#!/bin/bash
# Oura Morning Readiness Brief - Maximum Insights

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$DIR")"
VENV_PATH="$SKILL_DIR/.venv"
ENV_FILE="$SKILL_DIR/.env"

if [ -f "$VENV_PATH/bin/activate" ]; then
    source "$VENV_PATH/bin/activate"
else
    echo "Error: Virtual environment not found at $VENV_PATH"
    exit 1
fi

PYTHON_CLI="$SKILL_DIR/cli.py"

# Fetch data in JSON
SLEEP_JSON=$(python3 "$PYTHON_CLI" --env-file "$ENV_FILE" --format json sleep)
READINESS_JSON=$(python3 "$PYTHON_CLI" --env-file "$ENV_FILE" --format json readiness)
TRENDS_JSON=$(python3 "$PYTHON_CLI" --env-file "$ENV_FILE" --format json trends)

python3 - <<EOF
import json
from datetime import datetime

def fmt_dur(sec):
    h = sec // 3600
    m = (sec % 3600) // 60
    return f"{h}h {m}m"

sleep_data = json.loads('''$SLEEP_JSON''')
readiness_data = json.loads('''$READINESS_JSON''')
trends_data = json.loads('''$TRENDS_JSON''')

s_item = sleep_data.get('item', {})
s_detail = sleep_data.get('detail', {})
r_item = readiness_data.get('item', {})
trend_items = trends_data.get('items', [])
trend_sessions = trends_data.get('sessions', [])

print(f"OURA INSIGHT BRIEF — {datetime.now().strftime('%a %b %d, %Y')}\n")

# 1. LAST NIGHT ANALYSIS
print("*LAST NIGHT DATA* 💤")
dur = s_detail.get('total_sleep_duration', 0)
deep = s_detail.get('deep_sleep_duration', 0)
rem = s_detail.get('rem_sleep_duration', 0)
awake = s_detail.get('awake_time', 0)

print(f"Total Sleep: *{fmt_dur(dur)}* (Score: *{s_item.get('score', 0)}*)")
print(f"- Deep Sleep: *{fmt_dur(deep)}*")
print(f"- REM Sleep: *{fmt_dur(rem)}*")
print(f"- Time Awake: *{fmt_dur(awake)}*")
print(f"Efficiency: *{s_detail.get('efficiency', 0)}%*")
print(f"Lowest RHR: *{s_detail.get('lowest_heart_rate', 0)} bpm*")
print(f"Avg HRV: *{s_detail.get('average_hrv', 0)} ms*\n")

# 2. TODAY'S STRATEGY
print("*TODAY'S STRATEGY* 🔋")
score = r_item.get('score', 0)
if score >= 85:
    msg = "🚀 *Peak performance.* You're in an optimal state for deep work and high-intensity output."
elif score >= 70:
    msg = "⚖️ *Steady state.* Good capacity for work, but keep a balanced pace."
else:
    msg = "🛌 *Recovery mode.* Focus on low-energy tasks and active recovery."

print(f"Readiness: *{score}*")
print(f"Insight: {msg}\n")

# 3. DETAILED TRENDS (24h Delta)
print("*24-HOUR TRENDS* 📈")
if len(trend_sessions) >= 2:
    cur = trend_sessions[-1]
    prev = trend_sessions[-2]
    
    # RHR
    r_diff = cur.get('lowest_heart_rate', 0) - prev.get('lowest_heart_rate', 0)
    r_msg = f"*{abs(r_diff)} bpm higher*" if r_diff > 0 else f"*{abs(r_diff)} bpm lower*"
    r_status = "⚠️" if r_diff > 1 else "✅"
    print(f"{r_status} RHR: {r_msg} than yesterday.")
    
    # HRV
    h_diff = cur.get('average_hrv', 0) - prev.get('average_hrv', 0)
    h_msg = f"*{abs(h_diff)} ms higher*" if h_diff > 0 else f"*{abs(h_diff)} ms lower*"
    h_status = "✅" if h_diff > 0 else "⚠️"
    print(f"{h_status} HRV: {h_msg} than yesterday.")
    
    # Sleep
    d_diff = cur.get('total_sleep_duration', 0) - prev.get('total_sleep_duration', 0)
    d_msg = f"*{fmt_dur(abs(d_diff))} more*" if d_diff > 0 else f"*{fmt_dur(abs(d_diff))} less*"
    print(f"📅 Sleep: {d_msg} than yesterday.")
    
    if r_diff > 1 and h_diff < 0:
        print("\n*Note*: The combo of higher RHR and lower HRV suggests your body is still processing stress or a late meal. Prioritize hydration and an early bedtime.")

EOF
```

