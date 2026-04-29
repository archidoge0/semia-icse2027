---
name: whoop
description: Access Whoop wearable health data (sleep, recovery, strain, HRV, workouts) and generate interactive charts. Use when the user asks about sleep quality, recovery scores, strain levels, HRV trends, workout data, or wants health visualizations/graphs from their Whoop band.
---

# Whoop

Query health metrics from the Whoop API and generate interactive HTML charts.

## Setup (first time only)

### 1. Create a Whoop Developer App

1. Go to [developer-dashboard.whoop.com](https://developer-dashboard.whoop.com)
2. Sign in with your Whoop account credentials
3. Create a Team if prompted (any name works)
4. Click **Create App** (or go to [apps/create](https://developer-dashboard.whoop.com/apps/create))
5. Fill in:
   - **App name**: anything (e.g., "Clawdbot")
   - **Scopes**: select ALL: `read:recovery`, `read:cycles`, `read:workout`, `read:sleep`, `read:profile`, `read:body_measurement`
   - **Redirect URI**: `http://localhost:9876/callback`
6. Click **Create** — you'll get a **Client ID** and **Client Secret**

### 2. Authenticate

Run the OAuth login flow with your credentials:

```bash
python3 scripts/whoop_auth.py login \
  --client-id YOUR_CLIENT_ID \
  --client-secret YOUR_CLIENT_SECRET
```

This opens a browser for Whoop authorization. Log in and approve access. Tokens are stored in `~/.clawdbot/whoop-tokens.json` and auto-refresh.

Check status: `python3 scripts/whoop_auth.py status`

## Fetching Data

Use `scripts/whoop_data.py` to get JSON data:

```bash
# Sleep (last 7 days default)
python3 scripts/whoop_data.py sleep --days 14

# Recovery scores
python3 scripts/whoop_data.py recovery --days 30

# Strain/cycles
python3 scripts/whoop_data.py cycles --days 7

# Workouts
python3 scripts/whoop_data.py workouts --days 30

# Combined summary with averages
python3 scripts/whoop_data.py summary --days 7

# Custom date range
python3 scripts/whoop_data.py sleep --start 2026-01-01 --end 2026-01-15

# User profile / body measurements
python3 scripts/whoop_data.py profile
python3 scripts/whoop_data.py body
```

Output is JSON to stdout. Parse it to answer user questions.

## Generating Charts

Use `scripts/whoop_chart.py` for interactive HTML visualizations:

```bash
# Sleep analysis (performance + stages)
python3 scripts/whoop_chart.py sleep --days 30

# Recovery bars (color-coded green/yellow/red)
python3 scripts/whoop_chart.py recovery --days 30

# Strain & calories trend
python3 scripts/whoop_chart.py strain --days 90

# HRV & resting heart rate trend
python3 scripts/whoop_chart.py hrv --days 90

# Full dashboard (all 4 charts)
python3 scripts/whoop_chart.py dashboard --days 30

# Save to specific file
python3 scripts/whoop_chart.py dashboard --days 90 --output ~/Desktop/whoop.html
```

Charts open automatically in the default browser. They use Chart.js with dark theme, stat cards, and tooltips.

## Answering Questions

| User asks | Action |
|-----------|--------|
| "How did I sleep?" | `whoop_data.py summary --days 7`, report sleep performance + hours |
| "How's my recovery?" | `whoop_data.py recovery --days 7`, report scores + trend |
| "Show me a chart for the last month" | `whoop_chart.py dashboard --days 30` |
| "Is my HRV improving?" | `whoop_data.py recovery --days 30`, analyze trend |
| "How much did I train this week?" | `whoop_data.py workouts --days 7`, list activities |

## Key Metrics

- **Recovery** (0-100%): Green ≥67%, Yellow 34-66%, Red <34%
- **Strain** (0-21): Daily exertion score based on HR
- **Sleep Performance**: Actual sleep vs. sleep needed
- **HRV** (ms): Higher = better recovery, track trend over time
- **RHR** (bpm): Lower = better cardiovascular fitness

## Health Analysis

When the user asks about their health, trends, or wants insights, use `references/health_analysis.md` for:
- Science-backed interpretation of HRV, RHR, sleep stages, recovery, strain, SpO2
- Normal ranges by age and fitness level
- Pattern detection (day-of-week effects, sleep debt, overtraining signals)
- Actionable recommendations based on data
- Red flags that suggest medical consultation

### Analysis workflow
1. Fetch data: `python3 scripts/whoop_data.py summary --days N`
2. Read `references/health_analysis.md` for interpretation framework
3. Apply the 5-step analysis: Status → Trends → Patterns → Insights → Flags
4. Always include disclaimer that this is not medical advice

## References

- `references/api.md` — endpoint details, response schemas, pagination
- `references/health_analysis.md` — science-backed health data interpretation guide

## [Additional Markdown]

### references/api.md

# Whoop API Reference

Base URL: `https://api.prod.whoop.com/developer/v2`

> **Note**: v1 endpoints return 404 for sleep and recovery. Use v2 for all endpoints.
> All requests require a custom User-Agent header (Cloudflare blocks Python's default).

## Authentication
OAuth 2.0 Authorization Code flow.
- Auth URL: `https://api.prod.whoop.com/oauth/oauth2/auth`
- Token URL: `https://api.prod.whoop.com/oauth/oauth2/token`
- Scopes: `read:recovery read:cycles read:workout read:sleep read:profile read:body_measurement`

## Endpoints

### User
- `GET /user/profile/basic` → `{user_id, email, first_name, last_name}`
- `GET /user/measurement/body` → `{height_meter, weight_kilogram, max_heart_rate}`

### Sleep
- `GET /activity/sleep` → paginated list (params: start, end, limit, nextToken)
- `GET /activity/sleep/{sleepId}` → single sleep
- Score fields: `stage_summary` (total_in_bed, awake, light, deep/SWS, REM), `sleep_performance_percentage`, `sleep_consistency_percentage`, `sleep_efficiency_percentage`, `respiratory_rate`
- `sleep_needed`: baseline_milli, need_from_sleep_debt, need_from_recent_strain, need_from_recent_nap

### Recovery
- `GET /recovery` → paginated list
- `GET /recovery/cycle/{cycleId}` → single recovery for cycle
- Score fields: `recovery_score` (0-100%), `resting_heart_rate`, `hrv_rmssd_milli`, `spo2_percentage`, `skin_temp_celsius`
- Recovery zones: Green (67-100%), Yellow (34-66%), Red (0-33%)

### Cycles (Strain)
- `GET /cycle` → paginated list
- `GET /cycle/{cycleId}` → single cycle
- Score fields: `strain` (0-21 scale), `kilojoule`, `average_heart_rate`, `max_heart_rate`

### Workouts
- `GET /activity/workout` → paginated list
- `GET /activity/workout/{workoutId}` → single workout
- Score fields: `strain`, `average_heart_rate`, `max_heart_rate`, `kilojoule`, `distance_meter`, `altitude_gain_meter`, `zone_duration` (HR zones in ms)

## Pagination
All collection endpoints support: `limit` (max 25), `start` (ISO datetime), `end` (ISO datetime), `nextToken`.
Response: `{records: [...], next_token: "..."}`.

## Rate Limits
Not officially documented. Use reasonable delays between batch requests.

### references/health_analysis.md

# Health Data Analysis Guide

Science-backed framework for interpreting Whoop metrics. Use this when the user asks about their health, trends, or wants insights from their data.

## HRV (Heart Rate Variability) - RMSSD in milliseconds

### What it means
HRV measures the variation in time between heartbeats. It reflects autonomic nervous system (ANS) balance — specifically parasympathetic (rest-and-digest) activity. Higher HRV = more adaptable, resilient nervous system.

### Normal ranges (RMSSD, wrist-based wearable)
| Age | Low | Normal | High |
|-----|-----|--------|------|
| 20-29 | <25ms | 25-105ms | >105ms |
| 30-39 | <20ms | 20-80ms | >80ms |
| 40-49 | <15ms | 15-60ms | >60ms |
| 50-59 | <12ms | 12-45ms | >45ms |
| 60+ | <10ms | 10-35ms | >35ms |

*Note: Wrist-based HRV (like Whoop) tends to read lower than chest strap. Individual baseline matters more than population norms.*

### Interpretation
- **Trend matters more than absolute value** — compare to personal 30-day rolling average
- **Declining HRV trend** (>10% below baseline for 3+ days): suggests accumulated stress, poor recovery, illness onset, or overtraining
- **Rising HRV trend**: improved fitness, better recovery, reduced stress
- **Acute drop**: poor sleep, alcohol, illness, intense training, emotional stress
- **Very low HRV** (<15ms consistently): consider medical consultation — linked to cardiovascular risk, chronic stress, autonomic dysfunction

### Key research findings
- Low HRV is associated with increased cardiovascular mortality (Harvard Health, PMC5624990)
- HRV reflects both physical AND psychological stress load
- 7-day rolling average provides more meaningful context than daily values
- Reduced RMSSD in athletes associated with fatigue and overtraining (Nature, 2025)

---

## Resting Heart Rate (RHR)

### Normal ranges
| Fitness level | RHR (bpm) |
|--------------|-----------|
| Athlete | 40-55 |
| Active adult | 55-65 |
| Average adult | 60-80 |
| Sedentary | 70-90 |
| Concerning | >90 |

### Interpretation
- **Trend matters**: RHR rising 3-5+ bpm above personal baseline for several days suggests accumulated fatigue, stress, illness, or dehydration
- **Acute spike**: alcohol, poor sleep, illness onset, overtraining
- **Decreasing RHR over weeks/months**: improving cardiovascular fitness
- **High RHR + Low HRV**: strong signal of poor recovery or health concern

---

## Sleep Analysis

### Optimal distribution (for 7-8h total sleep)
| Stage | % of total | Ideal duration (8h) | Function |
|-------|-----------|---------------------|----------|
| Deep (SWS) | 15-25% | 1.2-2.0h | Physical restoration, growth hormone, immune function, memory consolidation |
| REM | 20-25% | 1.6-2.0h | Emotional processing, learning, creativity, memory |
| Light | 50-60% | 4.0-4.8h | Transition stage, some memory processing |
| Awake | <10% | <0.8h | Normal brief awakenings |

### Key thresholds
- **Total sleep needed** (adults): 7-9 hours (CDC recommendation)
- **Sleep performance <70%**: consistently getting less sleep than body needs
- **Deep sleep <1h**: concerning — reduced physical recovery, weakened immunity
- **REM sleep <1.2h**: may affect emotional regulation, learning
- **Sleep efficiency <85%**: spending too much time awake in bed — possible sleep hygiene issues
- **High disturbance count** (>15/night): possible environment issues, sleep apnea, stress
- **Sleep consistency <70%**: irregular sleep schedule disrupts circadian rhythm

### Factors that reduce deep sleep
- Alcohol, caffeine (within 6h), late heavy meals, screen time, irregular schedule, aging

### Factors that increase deep sleep
- Exercise (not too close to bedtime), cool room temperature, consistent schedule, stress management

---

## Recovery Score (Whoop-specific, 0-100%)

### Zones
| Zone | Range | Meaning | Recommendation |
|------|-------|---------|---------------|
| Green | 67-100% | Well recovered | Ready for high strain |
| Yellow | 34-66% | Moderate recovery | Light to moderate activity |
| Red | 0-33% | Poor recovery | Rest, active recovery only |

### Components that drive recovery
1. HRV (primary driver)
2. Resting heart rate
3. Sleep performance
4. SpO2
5. Skin temperature

### Patterns to flag
- **3+ consecutive red days**: accumulated fatigue — recommend rest, check for illness
- **Yellow average over 2+ weeks**: chronic under-recovery — review sleep, stress, training load
- **Recovery drops on specific weekdays**: lifestyle pattern (e.g., alcohol on weekends, poor Monday sleep)

---

## Strain (0-21 scale)

### Ranges
| Level | Strain | Description |
|-------|--------|-------------|
| Light | 0-8 | Rest day, low activity |
| Moderate | 8-14 | Normal active day, light workout |
| High | 14-18 | Intense workout |
| Overreaching | 18-21 | Maximal effort, needs significant recovery |

### Strain vs Recovery balance
- **Strain consistently > Recovery capacity**: overtraining risk
- **Strain always < 8**: sedentary — may benefit from more activity
- **Optimal**: match strain to recovery — push on green days, rest on red days

---

## SpO2 (Blood Oxygen Saturation)

### Normal ranges
- **Normal**: 95-100%
- **Mild concern**: 92-95% (especially if persistent)
- **Concerning**: <92% — suggest medical evaluation
- **Sleep apnea indicator**: frequent dips below 90% during sleep

### Context
- Whoop measures SpO2 during sleep
- Altitude affects SpO2 (lower at elevation)
- Consistently low SpO2 + high disturbance count: possible sleep apnea

---

## Skin Temperature

### Interpretation
- Measured relative to personal baseline
- **Elevated** (>0.5°C above baseline): possible illness onset, hormonal changes, poor recovery
- **Consistent elevation for 2+ days**: monitor for illness symptoms
- **Normal fluctuations**: ±0.3°C day to day

---

## Analysis Framework

When analyzing user data, follow this structure:

### 1. Quick Status (current state)
- Latest recovery score + zone
- Last night's sleep performance + hours
- Current strain level
- Any immediate flags (very low HRV, high RHR, low SpO2)

### 2. Trend Analysis (7-30 day window)
- HRV trend (rising/stable/declining vs 30-day avg)
- RHR trend
- Sleep consistency
- Recovery zone distribution (% green/yellow/red)
- Strain load balance

### 3. Pattern Detection
- Day-of-week patterns (weekend effects, Monday drops)
- Sleep debt accumulation
- Strain-recovery mismatch
- Correlation between poor sleep → low recovery → next day

### 4. Actionable Insights (science-backed)
- Based on data, suggest specific improvements:
  - Sleep: timing, duration, environment, consistency
  - Recovery: rest days, stress management, hydration
  - Training: strain matching to recovery, periodization
  - Lifestyle: alcohol impact, screen time, schedule regularity

### 5. Flags / Alerts
- Consistently low HRV (<15ms) → suggest medical check
- SpO2 <92% regularly → possible sleep apnea, suggest evaluation
- RHR elevated 5+ bpm for 3+ days → illness/overtraining watch
- Sleep <6h average for 5+ days → serious sleep debt, health risk
- Recovery red for 3+ consecutive days → forced rest recommended

---

## Prompt Template for Analysis

When asked "how am I doing?" or similar, fetch summary data and analyze:

```
Based on [USER]'s Whoop data for the last [N] days:

METRICS:
- Avg Recovery: X% (zone)
- Avg HRV: Xms (vs 30-day baseline: Xms, trend: rising/falling)
- Avg RHR: Xbpm (vs baseline: Xbpm)
- Avg Sleep: Xh, performance X%
- Deep sleep avg: Xh (X% of total)
- REM avg: Xh (X% of total)
- Avg Strain: X
- SpO2 avg: X%

ANALYSIS:
[Apply the framework above — status, trends, patterns, insights, flags]
```

## Important Disclaimers
- This is NOT medical advice — always recommend consulting a doctor for health concerns
- Wearable data has limitations in accuracy
- Individual baselines matter more than population norms
- One bad day doesn't indicate a problem — look for patterns over 3+ days
- Context matters: travel, altitude, menstrual cycle, medication can all affect metrics


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rodrigouroz",
  "slug": "whoop-health-analysis",
  "displayName": "Whoop",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1769266238909,
    "commit": "https://github.com/clawdbot/skills/commit/f93e4bc50c450a1cbe1648793f09b681550080f3"
  },
  "history": []
}
```

### scripts/whoop_auth.py

```python
#!/usr/bin/env python3
"""
Whoop OAuth 2.0 Authentication Handler

Usage:
    # First-time login (opens browser)
    python3 whoop_auth.py login --client-id ID --client-secret SECRET

    # Get current access token (auto-refreshes if expired)
    python3 whoop_auth.py token

    # Check auth status
    python3 whoop_auth.py status

    # Logout (delete stored tokens)
    python3 whoop_auth.py logout

Tokens are stored in ~/.clawdbot/whoop-tokens.json
"""

import argparse
import base64
import http.server
import json
import os
import secrets
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

TOKEN_FILE = os.path.expanduser("~/.clawdbot/whoop-tokens.json")
AUTH_URL = "https://api.prod.whoop.com/oauth/oauth2/auth"
TOKEN_URL = "https://api.prod.whoop.com/oauth/oauth2/token"
USER_AGENT = "Clawdbot/1.0 (Whoop Integration)"
SCOPES = "offline read:recovery read:cycles read:workout read:sleep read:profile read:body_measurement"
REDIRECT_PORT = 9876
REDIRECT_URI = f"http://localhost:{REDIRECT_PORT}/callback"


def save_tokens(data):
    """Save token data to file."""
    os.makedirs(os.path.dirname(TOKEN_FILE), exist_ok=True)
    data["saved_at"] = time.time()
    tmp_path = f"{TOKEN_FILE}.tmp"
    with open(tmp_path, "w") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp_path, TOKEN_FILE)
    try:
        os.chmod(TOKEN_FILE, 0o600)
    except OSError:
        pass


def load_tokens():
    """Load token data from file."""
    if not os.path.exists(TOKEN_FILE):
        return None
    try:
        with open(TOKEN_FILE, "r") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None


def delete_tokens():
    """Delete stored tokens."""
    if os.path.exists(TOKEN_FILE):
        os.remove(TOKEN_FILE)
        print("Tokens deleted.")
    else:
        print("No tokens found.")


def is_expired(tokens):
    """Check if token is expired (with 5 min buffer)."""
    if not tokens:
        return True
    saved_at = tokens.get("saved_at", 0)
    expires_in = tokens.get("expires_in", 0)
    return time.time() > (saved_at + expires_in - 300)


def refresh_token(tokens):
    """Refresh the access token."""
    refresh = tokens.get("refresh_token")
    client_id = tokens.get("client_id")
    client_secret = tokens.get("client_secret")
    if not all([refresh, client_id, client_secret]):
        return None

    data = urllib.parse.urlencode({
        "grant_type": "refresh_token",
        "refresh_token": refresh,
        "client_id": client_id,
        "client_secret": client_secret,
    }).encode()

    req = urllib.request.Request(
        TOKEN_URL,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": USER_AGENT},
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            new_tokens = json.loads(resp.read())
        if "access_token" not in new_tokens:
            raise ValueError("No access_token in refresh response")
        new_tokens["client_id"] = client_id
        new_tokens["client_secret"] = client_secret
        save_tokens(new_tokens)
        return new_tokens
    except (urllib.error.HTTPError, urllib.error.URLError, json.JSONDecodeError, ValueError) as e:
        print(f"Error refreshing token: {e}", file=sys.stderr)
        return None


def get_valid_token():
    """Get a valid access token, refreshing if needed."""
    tokens = load_tokens()
    if not tokens:
        print("Not authenticated. Run: whoop_auth.py login", file=sys.stderr)
        sys.exit(1)

    if is_expired(tokens):
        tokens = refresh_token(tokens)
        if not tokens:
            print("Token refresh failed. Run: whoop_auth.py login", file=sys.stderr)
            sys.exit(1)

    access_token = tokens.get("access_token")
    if not access_token:
        print("No access token found. Run: whoop_auth.py login", file=sys.stderr)
        sys.exit(1)
    return access_token


def do_login(client_id, client_secret):
    """Start OAuth login flow."""
    if not client_id or not client_secret:
        print("Client ID and Client Secret are required.", file=sys.stderr)
        sys.exit(1)

    auth_code_holder = {"code": None, "error": None, "state": None}
    done_event = threading.Event()
    expected_state = secrets.token_urlsafe(16)

    class CallbackHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            if parsed.path != "/callback":
                self.send_response(404)
                self.end_headers()
                return

            params = urllib.parse.parse_qs(parsed.query)
            state = params.get("state", [None])[0]
            if state != expected_state:
                auth_code_holder["error"] = "Invalid state"
                self.send_response(400)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                self.wfile.write(b"<html><body><h2>Error: invalid state</h2></body></html>")
                done_event.set()
                return

            if "code" in params:
                auth_code_holder["code"] = params["code"][0]
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.end_headers()
                self.wfile.write(b"<html><body><h2>Authentication successful!</h2><p>You can close this tab.</p></body></html>")
                done_event.set()
                return

            error = params.get("error", ["Unknown error"])[0]
            auth_code_holder["error"] = error
            self.send_response(400)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(f"<html><body><h2>Error: {error}</h2></body></html>".encode())
            done_event.set()

        def log_message(self, format, *args):
            pass  # Suppress logs

    try:
        server = http.server.HTTPServer(("localhost", REDIRECT_PORT), CallbackHandler)
    except OSError as e:
        print(f"Error starting local server on port {REDIRECT_PORT}: {e}", file=sys.stderr)
        sys.exit(1)

    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()

    # Build auth URL
    params = urllib.parse.urlencode({
        "client_id": client_id,
        "response_type": "code",
        "redirect_uri": REDIRECT_URI,
        "scope": SCOPES,
        "state": expected_state,
    })
    auth_url = f"{AUTH_URL}?{params}"

    print(f"Opening browser for Whoop authorization...")
    print(f"If it doesn't open, visit: {auth_url}")
    try:
        webbrowser.open(auth_url)
    except Exception:
        pass

    # Wait for callback
    done_event.wait(timeout=180)
    server.shutdown()
    server.server_close()
    server_thread.join(timeout=5)

    if auth_code_holder["error"]:
        print(f"Error during authorization: {auth_code_holder['error']}", file=sys.stderr)
        sys.exit(1)

    if not auth_code_holder["code"]:
        print("Error: No authorization code received.", file=sys.stderr)
        sys.exit(1)

    # Exchange code for token (client_secret_post method)
    data = urllib.parse.urlencode({
        "grant_type": "authorization_code",
        "code": auth_code_holder["code"],
        "redirect_uri": REDIRECT_URI,
        "client_id": client_id,
        "client_secret": client_secret,
    }).encode()

    req = urllib.request.Request(
        TOKEN_URL,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": USER_AGENT},
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            tokens = json.loads(resp.read())
        if "access_token" not in tokens:
            raise ValueError("No access_token in token response")
        tokens["client_id"] = client_id
        tokens["client_secret"] = client_secret
        save_tokens(tokens)
        print("Authentication successful! Tokens saved.")
    except (urllib.error.HTTPError, urllib.error.URLError, json.JSONDecodeError, ValueError) as e:
        print(f"Error exchanging code for token: {e}", file=sys.stderr)
        sys.exit(1)


def do_status():
    """Show authentication status."""
    tokens = load_tokens()
    if not tokens:
        print("Status: Not authenticated")
        return

    expired = is_expired(tokens)
    print(f"Status: {'Expired' if expired else 'Active'}")
    print(f"Client ID: {tokens.get('client_id', 'N/A')[:8]}...")
    if not expired:
        remaining = (tokens.get("saved_at", 0) + tokens.get("expires_in", 0)) - time.time()
        print(f"Expires in: {int(remaining / 60)} minutes")
    print(f"Has refresh token: {'Yes' if tokens.get('refresh_token') else 'No'}")


def main():
    parser = argparse.ArgumentParser(description="Whoop OAuth Authentication")
    sub = parser.add_subparsers(dest="command")

    login_p = sub.add_parser("login", help="Start OAuth login flow")
    login_p.add_argument("--client-id", required=True)
    login_p.add_argument("--client-secret", required=True)

    sub.add_parser("token", help="Print current access token")
    sub.add_parser("status", help="Show auth status")
    sub.add_parser("logout", help="Delete stored tokens")

    args = parser.parse_args()

    if args.command == "login":
        do_login(args.client_id, args.client_secret)
    elif args.command == "token":
        print(get_valid_token())
    elif args.command == "status":
        do_status()
    elif args.command == "logout":
        delete_tokens()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/whoop_chart.py

```python
#!/usr/bin/env python3
"""
Whoop Chart Generator - Creates interactive HTML charts from Whoop data (ApexCharts)

Usage:
    # Sleep chart (last 30 days)
    python3 whoop_chart.py sleep [--days N] [--start DATE] [--end DATE] [--output FILE]

    # Recovery chart
    python3 whoop_chart.py recovery [--days N] [--output FILE]

    # Strain chart
    python3 whoop_chart.py strain [--days N] [--output FILE]

    # Combined dashboard (all metrics)
    python3 whoop_chart.py dashboard [--days N] [--output FILE]

    # HRV trend
    python3 whoop_chart.py hrv [--days N] [--output FILE]

Output: Interactive HTML file (opens in browser by default)
"""

import argparse
import json
import os
import sys
import tempfile
import webbrowser
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from whoop_data import get_sleep, get_recovery, get_cycles, get_workouts

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Whoop - {title}</title>
    <script src="https://cdn.jsdelivr.net/npm/apexcharts"></script>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #1a1a2e;
            color: #eee;
            padding: 20px;
            min-height: 100vh;
        }}
        .header {{
            text-align: center;
            margin-bottom: 30px;
        }}
        .header h1 {{
            font-size: 1.8em;
            color: #00f5d4;
            margin-bottom: 5px;
        }}
        .header p {{
            color: #888;
            font-size: 0.9em;
        }}
        .stats {{
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
            justify-content: center;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: #16213e;
            border-radius: 12px;
            padding: 15px 25px;
            text-align: center;
            min-width: 140px;
            border: 1px solid #0f3460;
        }}
        .stat-card .value {{
            font-size: 1.8em;
            font-weight: bold;
            color: #00f5d4;
        }}
        .stat-card .label {{
            font-size: 0.8em;
            color: #888;
            margin-top: 4px;
        }}
        .chart-container {{
            background: #16213e;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid #0f3460;
        }}
        .chart-container h3 {{
            color: #ccc;
            font-size: 0.95em;
            margin-bottom: 10px;
            padding-left: 5px;
        }}
        .dashboard-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }}
        @media (max-width: 768px) {{
            .dashboard-grid {{ grid-template-columns: 1fr; }}
        }}
        .recovery-green {{ color: #00c853; }}
        .recovery-yellow {{ color: #ffd600; }}
        .recovery-red {{ color: #ff1744; }}
        .no-data {{
            text-align: center;
            color: #888;
            padding: 40px 10px;
            font-size: 1rem;
        }}
        .footer {{
            text-align: center;
            color: #555;
            font-size: 0.75em;
            margin-top: 30px;
            padding-top: 15px;
            border-top: 1px solid #0f3460;
        }}
        .apexcharts-tooltip {{
            background: #16213e !important;
            border: 1px solid #0f3460 !important;
            color: #eee !important;
        }}
        .apexcharts-tooltip-title {{
            background: #0f3460 !important;
            color: #eee !important;
            border-bottom: 1px solid #1a1a2e !important;
        }}
        .apexcharts-xaxistooltip {{
            background: #16213e !important;
            border: 1px solid #0f3460 !important;
            color: #eee !important;
        }}
        .apexcharts-xaxistooltip-bottom::before,
        .apexcharts-xaxistooltip-bottom::after {{
            border-bottom-color: #0f3460 !important;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🏋️ {title}</h1>
        <p>{subtitle}</p>
    </div>
    {stats_html}
    {charts_html}
    <div class="footer">Last updated: {timestamp}</div>
    <script>
        const chartData = {chart_data};
        {chart_scripts}
    </script>
</body>
</html>"""


def format_date_short(iso_date):
    """Convert ISO date string to short format like 'Jan 24'."""
    dt = datetime.strptime(iso_date[:10], "%Y-%m-%d")
    return dt.strftime("%b %d").replace(" 0", " ")


def recovery_color(score):
    if score >= 67:
        return "#00c853"
    elif score >= 34:
        return "#ffd600"
    return "#ff1744"


def compute_moving_average(values, window=7):
    """Compute a simple moving average with given window size."""
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        window_vals = [v for v in values[start:i+1] if v is not None]
        if window_vals:
            result.append(round(sum(window_vals) / len(window_vals), 1))
        else:
            result.append(None)
    return result


def build_sleep_chart(days=30, start=None, end=None):
    """Build sleep chart data."""
    data = get_sleep(days=days, start=start, end=end)
    records = sorted(data["records"], key=lambda r: r["start"])

    dates = []
    short_dates = []
    performances = []
    hours_slept = []
    deep_sleep = []
    rem_sleep = []
    light_sleep = []

    for r in records:
        if not r.get("score") or r.get("nap"):
            continue
        dates.append(r["start"][:10])
        short_dates.append(format_date_short(r["start"][:10]))
        performances.append(r["score"].get("sleep_performance_percentage"))
        ss = r["score"].get("stage_summary", {})
        total = ss.get("total_in_bed_time_milli", 0)
        awake = ss.get("total_awake_time_milli", 0)
        hours_slept.append(round((total - awake) / 3600000, 1))
        deep_sleep.append(round(ss.get("total_slow_wave_sleep_time_milli", 0) / 3600000, 2))
        rem_sleep.append(round(ss.get("total_rem_sleep_time_milli", 0) / 3600000, 2))
        light_sleep.append(round(ss.get("total_light_sleep_time_milli", 0) / 3600000, 2))

    avg_perf = round(sum(p for p in performances if p) / max(len([p for p in performances if p]), 1), 1)
    avg_hours = round(sum(hours_slept) / max(len(hours_slept), 1), 1)

    stats = f"""
    <div class="stats">
        <div class="stat-card"><div class="value">{avg_perf}%</div><div class="label">Avg Performance</div></div>
        <div class="stat-card"><div class="value">{avg_hours}h</div><div class="label">Avg Sleep</div></div>
        <div class="stat-card"><div class="value">{len(records)}</div><div class="label">Nights</div></div>
    </div>"""

    charts = '<div class="chart-container"><h3>Sleep Performance & Duration</h3><div id="sleepChart"></div></div>'
    charts += '<div class="chart-container"><h3>Sleep Stages</h3><div id="sleepStagesChart"></div></div>'

    chart_data = {
        "dates": dates,
        "short_dates": short_dates,
        "performances": performances,
        "hours": hours_slept,
        "deep": deep_sleep,
        "rem": rem_sleep,
        "light": light_sleep,
    }

    scripts = """
    var sleepOpts = {
        chart: {
            type: 'line',
            height: 350,
            background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, zoomin: true, zoomout: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800, dynamicAnimation: { speed: 350 } }
        },
        series: [{
            name: 'Sleep Performance',
            type: 'line',
            data: chartData.performances
        }, {
            name: 'Hours Slept',
            type: 'line',
            data: chartData.hours
        }],
        xaxis: {
            categories: chartData.short_dates,
            labels: { style: { colors: '#888' } },
            axisBorder: { color: '#333' },
            axisTicks: { color: '#333' }
        },
        yaxis: [{
            title: { text: 'Performance %', style: { color: '#888' } },
            min: 0, max: 100,
            labels: { style: { colors: '#888' } }
        }, {
            opposite: true,
            title: { text: 'Hours', style: { color: '#888' } },
            min: 0,
            labels: { style: { colors: '#888' } }
        }],
        colors: ['#00f5d4', '#7b68ee'],
        stroke: { curve: 'smooth', width: [3, 3] },
        fill: {
            type: 'gradient',
            gradient: { shadeIntensity: 1, opacityFrom: 0.4, opacityTo: 0.05, stops: [0, 90, 100] }
        },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: {
            theme: 'dark',
            shared: true,
            x: { formatter: function(val, opts) { return chartData.dates[opts.dataPointIndex] ? chartData.dates[opts.dataPointIndex] : val; } },
            y: { formatter: function(val, opts) { return opts.seriesIndex === 0 ? val + '%' : val + 'h'; } }
        },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    };
    new ApexCharts(document.getElementById('sleepChart'), sleepOpts).render();

    var sleepStagesOpts = {
        chart: {
            type: 'area',
            height: 350,
            stacked: true,
            background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, zoomin: true, zoomout: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800 }
        },
        series: [{
            name: 'Deep Sleep',
            data: chartData.deep
        }, {
            name: 'REM Sleep',
            data: chartData.rem
        }, {
            name: 'Light Sleep',
            data: chartData.light
        }],
        xaxis: {
            categories: chartData.short_dates,
            labels: { style: { colors: '#888' } },
            axisBorder: { color: '#333' },
            axisTicks: { color: '#333' }
        },
        yaxis: {
            title: { text: 'Hours', style: { color: '#888' } },
            labels: { style: { colors: '#888' } }
        },
        colors: ['#1a237e', '#7b68ee', '#4fc3f7'],
        stroke: { curve: 'smooth', width: 2 },
        fill: {
            type: 'gradient',
            gradient: { shadeIntensity: 1, opacityFrom: 0.7, opacityTo: 0.3, stops: [0, 90, 100] }
        },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: {
            theme: 'dark',
            shared: true,
            y: { formatter: function(val) { return val ? val.toFixed(1) + 'h' : '0h'; } }
        },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    };
    new ApexCharts(document.getElementById('sleepStagesChart'), sleepStagesOpts).render();
    """

    return "Sleep Analysis", f"Last {days} days", stats, charts, chart_data, scripts


def build_recovery_chart(days=30, start=None, end=None):
    """Build recovery chart data."""
    data = get_recovery(days=days, start=start, end=end)
    records = sorted(data["records"], key=lambda r: r["created_at"])

    dates = []
    short_dates = []
    scores = []
    hrvs = []
    rhrs = []
    colors = []

    for r in records:
        if not r.get("score"):
            continue
        dates.append(r["created_at"][:10])
        short_dates.append(format_date_short(r["created_at"][:10]))
        score = r["score"].get("recovery_score", 0)
        scores.append(score)
        hrvs.append(round(r["score"].get("hrv_rmssd_milli", 0), 1))
        rhrs.append(r["score"].get("resting_heart_rate", 0))
        colors.append(recovery_color(score))

    avg_score = round(sum(scores) / max(len(scores), 1), 1)
    avg_hrv = round(sum(hrvs) / max(len(hrvs), 1), 1)
    avg_rhr = round(sum(rhrs) / max(len(rhrs), 1))

    stats = f"""
    <div class="stats">
        <div class="stat-card"><div class="value">{avg_score}%</div><div class="label">Avg Recovery</div></div>
        <div class="stat-card"><div class="value">{avg_hrv}ms</div><div class="label">Avg HRV</div></div>
        <div class="stat-card"><div class="value">{avg_rhr}bpm</div><div class="label">Avg RHR</div></div>
    </div>"""

    charts = '<div class="chart-container"><h3>Recovery Score</h3><div id="recoveryChart"></div></div>'

    chart_data = {"dates": dates, "short_dates": short_dates, "scores": scores, "hrvs": hrvs, "rhrs": rhrs, "colors": colors}

    scripts = """
    var recoveryOpts = {
        chart: {
            type: 'bar',
            height: 380,
            background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, zoomin: true, zoomout: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800, dynamicAnimation: { speed: 350 } }
        },
        series: [{ name: 'Recovery', data: chartData.scores }],
        xaxis: {
            categories: chartData.short_dates,
            labels: { style: { colors: '#888' } },
            axisBorder: { color: '#333' },
            axisTicks: { color: '#333' }
        },
        yaxis: {
            min: 0, max: 100,
            title: { text: 'Recovery %', style: { color: '#888' } },
            labels: { style: { colors: '#888' } }
        },
        plotOptions: {
            bar: {
                borderRadius: 4,
                distributed: true,
                columnWidth: '70%'
            }
        },
        colors: chartData.colors,
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: {
            theme: 'dark',
            x: { formatter: function(val, opts) { return chartData.dates[opts.dataPointIndex]; } },
            y: { formatter: function(val) { return val + '%'; } }
        },
        annotations: {
            yaxis: [{
                y: 67, y2: 100,
                borderColor: 'transparent',
                fillColor: '#00c853',
                opacity: 0.08,
                label: { text: 'Green', style: { color: '#00c853', background: 'transparent', fontSize: '10px' }, position: 'front', offsetX: -5 }
            }, {
                y: 34, y2: 66.9,
                borderColor: 'transparent',
                fillColor: '#ffd600',
                opacity: 0.06,
                label: { text: 'Yellow', style: { color: '#ffd600', background: 'transparent', fontSize: '10px' }, position: 'front', offsetX: -5 }
            }, {
                y: 0, y2: 33.9,
                borderColor: 'transparent',
                fillColor: '#ff1744',
                opacity: 0.06,
                label: { text: 'Red', style: { color: '#ff1744', background: 'transparent', fontSize: '10px' }, position: 'front', offsetX: -5 }
            }]
        },
        legend: { show: false },
        theme: { mode: 'dark' }
    };
    new ApexCharts(document.getElementById('recoveryChart'), recoveryOpts).render();
    """

    return "Recovery", f"Last {days} days", stats, charts, chart_data, scripts


def build_strain_chart(days=30, start=None, end=None):
    """Build strain chart data."""
    data = get_cycles(days=days, start=start, end=end)
    records = sorted(data["records"], key=lambda r: r["start"])

    dates = []
    short_dates = []
    strains = []
    cals = []

    for r in records:
        if not r.get("score"):
            continue
        dates.append(r["start"][:10])
        short_dates.append(format_date_short(r["start"][:10]))
        strains.append(round(r["score"].get("strain", 0), 1))
        cals.append(round(r["score"].get("kilojoule", 0) / 4.184))  # kJ to kcal

    avg_strain = round(sum(strains) / max(len(strains), 1), 1)
    avg_cals = round(sum(cals) / max(len(cals), 1))

    stats = f"""
    <div class="stats">
        <div class="stat-card"><div class="value">{avg_strain}</div><div class="label">Avg Strain</div></div>
        <div class="stat-card"><div class="value">{avg_cals}</div><div class="label">Avg Calories</div></div>
        <div class="stat-card"><div class="value">{len(records)}</div><div class="label">Days</div></div>
    </div>"""

    charts = '<div class="chart-container"><h3>Strain & Calories</h3><div id="strainChart"></div></div>'

    chart_data = {"dates": dates, "short_dates": short_dates, "strains": strains, "cals": cals}

    scripts = """
    var strainOpts = {
        chart: {
            type: 'line',
            height: 380,
            background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, zoomin: true, zoomout: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800, dynamicAnimation: { speed: 350 } }
        },
        series: [{
            name: 'Day Strain',
            data: chartData.strains
        }, {
            name: 'Calories',
            data: chartData.cals
        }],
        xaxis: {
            categories: chartData.short_dates,
            labels: { style: { colors: '#888' } },
            axisBorder: { color: '#333' },
            axisTicks: { color: '#333' }
        },
        yaxis: [{
            title: { text: 'Strain', style: { color: '#888' } },
            min: 0,
            labels: { style: { colors: '#888' } }
        }, {
            opposite: true,
            title: { text: 'Calories', style: { color: '#888' } },
            min: 0,
            labels: { style: { colors: '#888' } }
        }],
        colors: ['#ff6b35', '#ffd600'],
        stroke: { curve: 'smooth', width: [3, 3] },
        fill: {
            type: 'gradient',
            gradient: { shadeIntensity: 1, opacityFrom: 0.4, opacityTo: 0.05, stops: [0, 90, 100] }
        },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: {
            theme: 'dark',
            shared: true,
            x: { formatter: function(val, opts) { return chartData.dates[opts.dataPointIndex] || val; } },
            y: { formatter: function(val, opts) { return opts.seriesIndex === 1 ? val + ' kcal' : val.toFixed(1); } }
        },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    };
    new ApexCharts(document.getElementById('strainChart'), strainOpts).render();
    """

    return "Strain & Calories", f"Last {days} days", stats, charts, chart_data, scripts


def build_hrv_chart(days=30, start=None, end=None):
    """Build HRV trend chart."""
    data = get_recovery(days=days, start=start, end=end)
    records = sorted(data["records"], key=lambda r: r["created_at"])

    dates = []
    short_dates = []
    hrvs = []
    rhrs = []

    for r in records:
        if not r.get("score"):
            continue
        dates.append(r["created_at"][:10])
        short_dates.append(format_date_short(r["created_at"][:10]))
        hrvs.append(round(r["score"].get("hrv_rmssd_milli", 0), 1))
        rhrs.append(r["score"].get("resting_heart_rate", 0))

    # Compute 7-day moving average
    hrv_ma = compute_moving_average(hrvs, window=7)

    avg_hrv = round(sum(hrvs) / max(len(hrvs), 1), 1)
    min_hrv = round(min(hrvs)) if hrvs else 0
    max_hrv = round(max(hrvs)) if hrvs else 0

    stats = f"""
    <div class="stats">
        <div class="stat-card"><div class="value">{avg_hrv}ms</div><div class="label">Avg HRV</div></div>
        <div class="stat-card"><div class="value">{min_hrv}ms</div><div class="label">Min HRV</div></div>
        <div class="stat-card"><div class="value">{max_hrv}ms</div><div class="label">Max HRV</div></div>
    </div>"""

    charts = '<div class="chart-container"><h3>HRV & Resting Heart Rate</h3><div id="hrvChart"></div></div>'

    chart_data = {"dates": dates, "short_dates": short_dates, "hrvs": hrvs, "hrv_ma": hrv_ma, "rhrs": rhrs}

    scripts = """
    var hrvOpts = {
        chart: {
            type: 'line',
            height: 380,
            background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, zoomin: true, zoomout: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800, dynamicAnimation: { speed: 350 } }
        },
        series: [{
            name: 'HRV',
            data: chartData.hrvs
        }, {
            name: 'HRV 7-day Avg',
            data: chartData.hrv_ma
        }, {
            name: 'Resting HR',
            data: chartData.rhrs
        }],
        xaxis: {
            categories: chartData.short_dates,
            labels: { style: { colors: '#888' } },
            axisBorder: { color: '#333' },
            axisTicks: { color: '#333' }
        },
        yaxis: [{
            title: { text: 'HRV (ms)', style: { color: '#888' } },
            min: 0,
            labels: { style: { colors: '#888' } }
        }, {
            show: false,
            min: 0
        }, {
            opposite: true,
            title: { text: 'RHR (bpm)', style: { color: '#888' } },
            min: 0,
            labels: { style: { colors: '#888' } }
        }],
        colors: ['#00f5d4', '#00a896', '#ff6b6b'],
        stroke: { curve: 'smooth', width: [2, 3, 2], dashArray: [0, 0, 0] },
        fill: {
            type: ['gradient', 'none', 'gradient'],
            gradient: { shadeIntensity: 1, opacityFrom: 0.3, opacityTo: 0.05, stops: [0, 90, 100] }
        },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: {
            theme: 'dark',
            shared: true,
            x: { formatter: function(val, opts) { return chartData.dates[opts.dataPointIndex] || val; } },
            y: { formatter: function(val, opts) { return opts.seriesIndex === 2 ? val + ' bpm' : val + ' ms'; } }
        },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    };
    new ApexCharts(document.getElementById('hrvChart'), hrvOpts).render();
    """

    return "HRV & Resting Heart Rate", f"Last {days} days", stats, charts, chart_data, scripts


def build_dashboard(days=30, start=None, end=None):
    """Build combined dashboard."""
    # Fetch all data
    sleep_data = get_sleep(days=days, start=start, end=end)
    recovery_data = get_recovery(days=days, start=start, end=end)
    cycles_data = get_cycles(days=days, start=start, end=end)

    sleep_records = sorted(sleep_data["records"], key=lambda r: r["start"])
    recovery_records = sorted(recovery_data["records"], key=lambda r: r["created_at"])
    cycle_records = sorted(cycles_data["records"], key=lambda r: r["start"])

    # Process sleep data
    dates_sleep = []
    short_dates_sleep = []
    performances = []
    hours = []
    for r in sleep_records:
        if not r.get("score") or r.get("nap"):
            continue
        dates_sleep.append(r["start"][:10])
        short_dates_sleep.append(format_date_short(r["start"][:10]))
        performances.append(r["score"].get("sleep_performance_percentage"))
        ss = r["score"].get("stage_summary", {})
        total = ss.get("total_in_bed_time_milli", 0)
        awake = ss.get("total_awake_time_milli", 0)
        hours.append(round((total - awake) / 3600000, 1))

    # Process recovery data
    dates_rec = []
    short_dates_rec = []
    scores = []
    hrvs = []
    rec_colors = []
    for r in recovery_records:
        if not r.get("score"):
            continue
        dates_rec.append(r["created_at"][:10])
        short_dates_rec.append(format_date_short(r["created_at"][:10]))
        score = r["score"].get("recovery_score", 0)
        scores.append(score)
        hrvs.append(round(r["score"].get("hrv_rmssd_milli", 0), 1))
        rec_colors.append(recovery_color(score))

    # Process strain data
    dates_strain = []
    short_dates_strain = []
    strains = []
    for r in cycle_records:
        if not r.get("score"):
            continue
        dates_strain.append(r["start"][:10])
        short_dates_strain.append(format_date_short(r["start"][:10]))
        strains.append(round(r["score"].get("strain", 0), 1))

    # Compute HRV moving average
    hrv_ma = compute_moving_average(hrvs, window=7)

    # Stats
    avg_perf = round(sum(p for p in performances if p) / max(len([p for p in performances if p]), 1), 1)
    avg_score = round(sum(scores) / max(len(scores), 1), 1)
    avg_strain = round(sum(strains) / max(len(strains), 1), 1)
    avg_hrv = round(sum(hrvs) / max(len(hrvs), 1), 1)

    stats = f"""
    <div class="stats">
        <div class="stat-card"><div class="value">{avg_score}%</div><div class="label">Avg Recovery</div></div>
        <div class="stat-card"><div class="value">{avg_perf}%</div><div class="label">Avg Sleep Perf</div></div>
        <div class="stat-card"><div class="value">{avg_strain}</div><div class="label">Avg Strain</div></div>
        <div class="stat-card"><div class="value">{avg_hrv}ms</div><div class="label">Avg HRV</div></div>
    </div>"""

    charts = """
    <div class="dashboard-grid">
        <div class="chart-container"><h3>Recovery</h3><div id="recoveryChart"></div></div>
        <div class="chart-container"><h3>Sleep Performance</h3><div id="sleepChart"></div></div>
        <div class="chart-container"><h3>Day Strain</h3><div id="strainChart"></div></div>
        <div class="chart-container"><h3>HRV Trend</h3><div id="hrvChart"></div></div>
    </div>"""

    chart_data = {
        "dates_sleep": dates_sleep, "short_dates_sleep": short_dates_sleep,
        "performances": performances, "hours": hours,
        "dates_rec": dates_rec, "short_dates_rec": short_dates_rec,
        "scores": scores, "rec_colors": rec_colors,
        "dates_strain": dates_strain, "short_dates_strain": short_dates_strain,
        "strains": strains,
        "hrvs": hrvs, "hrv_ma": hrv_ma,
    }

    scripts = """
    // Recovery chart with zone annotations
    new ApexCharts(document.getElementById('recoveryChart'), {
        chart: { type: 'bar', height: 280, background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800 }
        },
        series: [{ name: 'Recovery', data: chartData.scores }],
        xaxis: { categories: chartData.short_dates_rec, labels: { style: { colors: '#888' }, rotate: -45 }, axisBorder: { color: '#333' } },
        yaxis: { min: 0, max: 100, labels: { style: { colors: '#888' } } },
        plotOptions: { bar: { borderRadius: 3, distributed: true, columnWidth: '75%' } },
        colors: chartData.rec_colors,
        grid: { borderColor: '#333', strokeDashArray: 3 },
        annotations: {
            yaxis: [
                { y: 67, y2: 100, fillColor: '#00c853', opacity: 0.07 },
                { y: 34, y2: 66.9, fillColor: '#ffd600', opacity: 0.05 },
                { y: 0, y2: 33.9, fillColor: '#ff1744', opacity: 0.05 }
            ]
        },
        tooltip: { theme: 'dark', y: { formatter: function(val) { return val + '%'; } } },
        legend: { show: false },
        theme: { mode: 'dark' }
    }).render();

    // Sleep performance chart
    new ApexCharts(document.getElementById('sleepChart'), {
        chart: { type: 'area', height: 280, background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800 }
        },
        series: [{ name: 'Sleep Performance', data: chartData.performances }, { name: 'Hours Slept', data: chartData.hours }],
        xaxis: { categories: chartData.short_dates_sleep, labels: { style: { colors: '#888' }, rotate: -45 }, axisBorder: { color: '#333' } },
        yaxis: [
            { min: 0, max: 100, title: { text: '%', style: { color: '#888' } }, labels: { style: { colors: '#888' } } },
            { opposite: true, min: 0, max: 12, title: { text: 'Hours', style: { color: '#888' } }, labels: { style: { colors: '#888' } } }
        ],
        colors: ['#7b68ee', '#00f5d4'],
        stroke: { curve: 'smooth', width: [3, 2] },
        fill: { type: 'gradient', gradient: { shadeIntensity: 1, opacityFrom: 0.35, opacityTo: 0.0, stops: [0, 95, 100] } },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: { theme: 'dark', shared: true },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    }).render();

    // Strain chart
    new ApexCharts(document.getElementById('strainChart'), {
        chart: { type: 'area', height: 280, background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800 }
        },
        series: [{ name: 'Day Strain', data: chartData.strains }],
        xaxis: { categories: chartData.short_dates_strain, labels: { style: { colors: '#888' }, rotate: -45 }, axisBorder: { color: '#333' } },
        yaxis: { min: 0, max: 21, title: { text: 'Strain', style: { color: '#888' } }, labels: { style: { colors: '#888' } } },
        colors: ['#ff6b35'],
        stroke: { curve: 'smooth', width: 3 },
        fill: { type: 'gradient', gradient: { shadeIntensity: 1, opacityFrom: 0.35, opacityTo: 0.0, stops: [0, 95, 100] } },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: { theme: 'dark', y: { formatter: function(val) { return val.toFixed(1); } } },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    }).render();

    // HRV chart with 7-day moving average
    new ApexCharts(document.getElementById('hrvChart'), {
        chart: { type: 'line', height: 280, background: 'transparent',
            toolbar: { show: true, tools: { download: true, zoom: true, pan: true, reset: true } },
            zoom: { enabled: true },
            animations: { enabled: true, easing: 'easeinout', speed: 800 }
        },
        series: [{ name: 'HRV', type: 'area', data: chartData.hrvs }, { name: '7-day Avg', type: 'line', data: chartData.hrv_ma }],
        xaxis: { categories: chartData.short_dates_rec, labels: { style: { colors: '#888' }, rotate: -45 }, axisBorder: { color: '#333' } },
        yaxis: { min: 0, title: { text: 'HRV (ms)', style: { color: '#888' } }, labels: { style: { colors: '#888' } } },
        colors: ['#00f5d4', '#00a896'],
        stroke: { curve: 'smooth', width: [2, 3] },
        fill: { type: ['gradient', 'solid'], gradient: { shadeIntensity: 1, opacityFrom: 0.3, opacityTo: 0.0, stops: [0, 95, 100] }, opacity: [1, 0] },
        grid: { borderColor: '#333', strokeDashArray: 3 },
        tooltip: { theme: 'dark', shared: true, y: { formatter: function(val) { return val.toFixed(1) + ' ms'; } } },
        legend: { labels: { colors: '#eee' } },
        theme: { mode: 'dark' }
    }).render();
    """

    return "Health Dashboard", f"Last {days} days", stats, charts, chart_data, scripts


def generate_html(title, subtitle, stats_html, charts_html, chart_data, chart_scripts, output=None):
    """Generate and optionally open the HTML file."""
    has_data = any(
        isinstance(value, (list, tuple)) and len(value) > 0
        for value in (chart_data or {}).values()
    )
    if not has_data:
        stats_html = ""
        charts_html = '<div class="chart-container"><div class="no-data">No data available</div></div>'
        chart_data = {}
        chart_scripts = ""

    timestamp = datetime.now().strftime("%b %d, %Y at %I:%M %p")

    html = HTML_TEMPLATE.format(
        title=title,
        subtitle=subtitle,
        stats_html=stats_html,
        charts_html=charts_html,
        chart_data=json.dumps(chart_data),
        chart_scripts=chart_scripts,
        timestamp=timestamp,
    )

    if output:
        filepath = os.path.abspath(output)
        output_dir = os.path.dirname(filepath)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
    else:
        fd, filepath = tempfile.mkstemp(suffix=".html", prefix="whoop_")
        os.close(fd)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Chart saved to: {filepath}")

    # Open in browser
    try:
        webbrowser.open(f"file://{filepath}")
    except Exception:
        pass
    return filepath


def main():
    parser = argparse.ArgumentParser(description="Generate Whoop health charts")
    sub = parser.add_subparsers(dest="command")

    for cmd in ["sleep", "recovery", "strain", "hrv", "dashboard"]:
        p = sub.add_parser(cmd)
        p.add_argument("--days", type=int, default=30)
        p.add_argument("--start", help="ISO date")
        p.add_argument("--end", help="ISO date")
        p.add_argument("--output", "-o", help="Output HTML file path")

    args = parser.parse_args()

    builders = {
        "sleep": build_sleep_chart,
        "recovery": build_recovery_chart,
        "strain": build_strain_chart,
        "hrv": build_hrv_chart,
        "dashboard": build_dashboard,
    }

    if args.command not in builders:
        parser.print_help()
        sys.exit(1)

    title, subtitle, stats, charts, data, scripts = builders[args.command](
        days=args.days, start=args.start, end=args.end
    )
    generate_html(title, subtitle, stats, charts, data, scripts, args.output)


if __name__ == "__main__":
    main()
```

### scripts/whoop_data.py

```python
#!/usr/bin/env python3
"""
Whoop Data Fetcher - Retrieve health data from Whoop API

Usage:
    # Get sleep data (last 7 days by default)
    python3 whoop_data.py sleep [--days N] [--start DATE] [--end DATE]

    # Get recovery data
    python3 whoop_data.py recovery [--days N] [--start DATE] [--end DATE]

    # Get cycles (strain)
    python3 whoop_data.py cycles [--days N] [--start DATE] [--end DATE]

    # Get workouts
    python3 whoop_data.py workouts [--days N] [--start DATE] [--end DATE]

    # Get user profile
    python3 whoop_data.py profile

    # Get body measurements
    python3 whoop_data.py body

    # Get all data summary
    python3 whoop_data.py summary [--days N]

Output: JSON to stdout
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
import urllib.request
import urllib.parse

# Add scripts dir to path for auth import
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from whoop_auth import get_valid_token

API_BASE = "https://api.prod.whoop.com/developer/v2"
USER_AGENT = "Clawdbot/1.0 (Whoop Integration)"


def api_get(endpoint, params=None):
    """Make authenticated GET request to Whoop API."""
    token = get_valid_token()
    url = f"{API_BASE}{endpoint}"
    if params:
        url += "?" + urllib.parse.urlencode(params)

    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    })

    max_retries = 3
    backoff_seconds = 1
    transient_codes = {429, 500, 502, 503, 504}
    for attempt in range(max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            error_body = e.read().decode() if e.fp else ""
            if e.code in transient_codes and attempt < max_retries:
                time.sleep(backoff_seconds)
                backoff_seconds *= 2
                continue
            print(f"API Error {e.code}: {error_body}", file=sys.stderr)
            sys.exit(1)
        except urllib.error.URLError as e:
            if attempt < max_retries:
                time.sleep(backoff_seconds)
                backoff_seconds *= 2
                continue
            print(f"API Error: {e}", file=sys.stderr)
            sys.exit(1)


def get_date_range(days=None, start=None, end=None):
    """Calculate start/end dates."""
    now = datetime.now(timezone.utc)
    if start:
        start_dt = _parse_iso_datetime(start)
    elif days:
        start_dt = now - timedelta(days=days)
    else:
        start_dt = now - timedelta(days=7)

    if end:
        end_dt = _parse_iso_datetime(end)
    else:
        end_dt = now

    return start_dt.isoformat(), end_dt.isoformat()


def _parse_iso_datetime(value):
    """Parse ISO date or datetime; date-only gets T00:00:00Z."""
    if len(value) == 10 and "T" not in value:
        value = f"{value}T00:00:00Z"
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def fetch_paginated(endpoint, params, key="records"):
    """Fetch all pages of a paginated endpoint."""
    all_records = []
    max_pages = 50
    pages = 0
    while True:
        pages += 1
        if pages > max_pages:
            print(f"Pagination cap reached ({max_pages} pages) for {endpoint}", file=sys.stderr)
            break
        data = api_get(endpoint, params)
        records = data.get(key, [])
        all_records.extend(records)
        next_token = data.get("next_token")
        if not next_token or not records:
            break
        params["nextToken"] = next_token
    return all_records


def get_sleep(days=None, start=None, end=None):
    """Get sleep data."""
    start_dt, end_dt = get_date_range(days, start, end)
    params = {"start": start_dt, "end": end_dt, "limit": 25}
    records = fetch_paginated("/activity/sleep", params)
    return {"type": "sleep", "count": len(records), "records": records}


def get_recovery(days=None, start=None, end=None):
    """Get recovery data."""
    start_dt, end_dt = get_date_range(days, start, end)
    params = {"start": start_dt, "end": end_dt, "limit": 25}
    records = fetch_paginated("/recovery", params)
    return {"type": "recovery", "count": len(records), "records": records}


def get_cycles(days=None, start=None, end=None):
    """Get cycle (strain) data."""
    start_dt, end_dt = get_date_range(days, start, end)
    params = {"start": start_dt, "end": end_dt, "limit": 25}
    records = fetch_paginated("/cycle", params)
    return {"type": "cycles", "count": len(records), "records": records}


def get_workouts(days=None, start=None, end=None):
    """Get workout data."""
    start_dt, end_dt = get_date_range(days, start, end)
    params = {"start": start_dt, "end": end_dt, "limit": 25}
    records = fetch_paginated("/activity/workout", params)
    return {"type": "workouts", "count": len(records), "records": records}


def get_profile():
    """Get user profile."""
    return api_get("/user/profile/basic")


def get_body():
    """Get body measurements."""
    return api_get("/user/measurement/body")


def get_summary(days=7):
    """Get a combined summary of all data."""
    sleep = get_sleep(days=days)
    recovery = get_recovery(days=days)
    cycles = get_cycles(days=days)
    workouts = get_workouts(days=days)

    # Calculate averages
    summary = {
        "period_days": days,
        "sleep": {
            "count": sleep["count"],
            "avg_performance": None,
            "avg_hours": None,
            "records": sleep["records"],
        },
        "recovery": {
            "count": recovery["count"],
            "avg_score": None,
            "avg_hrv": None,
            "avg_rhr": None,
            "records": recovery["records"],
        },
        "cycles": {
            "count": cycles["count"],
            "avg_strain": None,
            "records": cycles["records"],
        },
        "workouts": {
            "count": workouts["count"],
            "records": workouts["records"],
        },
    }

    # Sleep averages
    sleep_perfs = [r["score"]["sleep_performance_percentage"]
                   for r in sleep["records"]
                   if r.get("score") and r["score"].get("sleep_performance_percentage")]
    sleep_durations = []
    for r in sleep["records"]:
        if r.get("score") and r["score"].get("stage_summary"):
            total = r["score"]["stage_summary"].get("total_in_bed_time_milli", 0)
            awake = r["score"]["stage_summary"].get("total_awake_time_milli", 0)
            sleep_durations.append((total - awake) / 3600000)  # hours

    if sleep_perfs:
        summary["sleep"]["avg_performance"] = round(sum(sleep_perfs) / len(sleep_perfs), 1)
    if sleep_durations:
        summary["sleep"]["avg_hours"] = round(sum(sleep_durations) / len(sleep_durations), 1)

    # Recovery averages
    rec_scores = [r["score"]["recovery_score"]
                  for r in recovery["records"]
                  if r.get("score") and r["score"].get("recovery_score")]
    rec_hrvs = [r["score"]["hrv_rmssd_milli"]
                for r in recovery["records"]
                if r.get("score") and r["score"].get("hrv_rmssd_milli")]
    rec_rhrs = [r["score"]["resting_heart_rate"]
                for r in recovery["records"]
                if r.get("score") and r["score"].get("resting_heart_rate")]

    if rec_scores:
        summary["recovery"]["avg_score"] = round(sum(rec_scores) / len(rec_scores), 1)
    if rec_hrvs:
        summary["recovery"]["avg_hrv"] = round(sum(rec_hrvs) / len(rec_hrvs), 1)
    if rec_rhrs:
        summary["recovery"]["avg_rhr"] = round(sum(rec_rhrs) / len(rec_rhrs), 1)

    # Strain averages
    strains = [r["score"]["strain"]
               for r in cycles["records"]
               if r.get("score") and r["score"].get("strain")]
    if strains:
        summary["cycles"]["avg_strain"] = round(sum(strains) / len(strains), 1)

    return summary


def main():
    parser = argparse.ArgumentParser(description="Fetch Whoop health data")
    sub = parser.add_subparsers(dest="command")

    for cmd in ["sleep", "recovery", "cycles", "workouts"]:
        p = sub.add_parser(cmd)
        p.add_argument("--days", type=int, default=7)
        p.add_argument("--start", help="ISO date (e.g., 2026-01-01)")
        p.add_argument("--end", help="ISO date")

    sub.add_parser("profile")
    sub.add_parser("body")

    summary_p = sub.add_parser("summary")
    summary_p.add_argument("--days", type=int, default=7)

    args = parser.parse_args()

    if args.command == "sleep":
        result = get_sleep(args.days, args.start, args.end)
    elif args.command == "recovery":
        result = get_recovery(args.days, args.start, args.end)
    elif args.command == "cycles":
        result = get_cycles(args.days, args.start, args.end)
    elif args.command == "workouts":
        result = get_workouts(args.days, args.start, args.end)
    elif args.command == "profile":
        result = get_profile()
    elif args.command == "body":
        result = get_body()
    elif args.command == "summary":
        result = get_summary(args.days)
    else:
        parser.print_help()
        sys.exit(1)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

