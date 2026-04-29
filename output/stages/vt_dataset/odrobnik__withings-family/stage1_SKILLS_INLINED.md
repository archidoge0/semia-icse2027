---
name: withings-family
description: Fetches health data from the Withings API for multiple family members including weight, body composition (fat, muscle, bone, water), activity, and sleep. Use this skill when the user asks about their or their family's Withings data, weight history, body metrics, daily steps, sleep quality, or any health measurement from Withings devices.
version: 1.1.1
homepage: https://github.com/odrobnik/withings-family-skill
metadata: {"openclaw": {"emoji": "⚖️", "requires": {"bins": ["python3"], "env": ["WITHINGS_CLIENT_ID", "WITHINGS_CLIENT_SECRET"]}}}
---

This skill allows you to interact with Withings accounts for **multiple family members** to retrieve comprehensive health metrics from Withings devices (smart scales, sleep analyzers, activity trackers, etc.).

## Multi-User Support

This skill natively supports multiple users with per-user token files:

```
tokens-alice.json
tokens-bob.json
tokens-charlie.json
```

Each family member authenticates once via OAuth. Their tokens are stored separately and refreshed automatically. No token copying or switching required — just pass the user ID as the first argument.

```bash
python3 scripts/withings.py alice weight
python3 scripts/withings.py bob sleep
python3 scripts/withings.py charlie activity
```

## When to Use This Skill

Use this skill when the user:
- Asks about their **weight** or weight history
- Wants to see their **body composition** (fat %, muscle mass, bone mass, hydration)
- Requests their **daily activity** (steps, distance, calories burned)
- Asks about their **sleep data** (duration, quality, deep sleep, REM)
- Mentions "Withings" or any Withings device (Body+, Sleep Analyzer, ScanWatch, etc.)
- Wants to track their or their **family's** health progress over time

## Setup: Creating a Withings Developer App

Before using this skill, you need to create a free Withings developer application to get your API credentials.

### Step 1: Create a Withings Developer Account

1. Go to [Withings Developer Portal](https://developer.withings.com/)
2. Click **Sign Up** or **Log In** if you already have a Withings account
3. Accept the Developer Terms of Service

### Step 2: Create Your Application

1. Navigate to **My Apps** → **Create an Application**
2. Fill in the application details:
   - **Application Name**: Choose a name (e.g., "My Moltbot Health")
   - **Description**: Brief description of your use case
   - **Contact Email**: Your email address
   - **Callback URL**: `http://localhost:18081` (required for OAuth)
   - **Application Type**: Select "Personal Use" or appropriate type
3. Submit the application

### Step 3: Get Your Credentials

Once your application is created:
1. Go to **My Apps** and select your application
2. You'll find:
   - **Client ID** → Set as `WITHINGS_CLIENT_ID` environment variable
   - **Client Secret** → Set as `WITHINGS_CLIENT_SECRET` environment variable

### Step 4: Configure Environment Variables

Add these to your Moltbot environment:
```bash
export WITHINGS_CLIENT_ID="your_client_id_here"
export WITHINGS_CLIENT_SECRET="your_client_secret_here"
```

Or create a `.env` file in `~/.openclaw/withings-family/.env` (legacy: `~/.moltbot/withings-family/.env`):
```
WITHINGS_CLIENT_ID=your_client_id_here
WITHINGS_CLIENT_SECRET=your_client_secret_here
```

## Configuration

The skill provides two scripts (in `scripts/`):
- **`scripts/withings_oauth_local.py`** — Automatic OAuth with local callback server (recommended)
- **`scripts/withings.py`** — Main CLI + manual OAuth

**Credentials location:** `~/.openclaw/withings-family/` (legacy: `~/.moltbot/withings-family/`)
- `.env` — Client ID/Secret (optional, can use ENV vars instead)
- `tokens-<userId>.json` — OAuth tokens per user (mode 600)

Before any data retrieval, check if the user is authenticated. If an error mentions "No token found", guide the user through the initial authentication process for that specific user.

## Authentication Methods

### Method A: Automatic OAuth (Recommended)

Uses a local callback server to capture the code automatically:

```bash
python3 {baseDir}/scripts/withings_oauth_local.py <userId>
```

Example:
```bash
python3 {baseDir}/scripts/withings_oauth_local.py alice
```

The script will:
1. Print the authorization URL
2. Start a local server on localhost:18081
3. Wait for the redirect
4. Automatically capture the code and exchange for tokens
5. Save tokens to `tokens-<userId>.json`

### Method B: Manual OAuth

Traditional two-step flow (see "Authentication" command below).

## Available Commands

All commands follow the format:
```bash
python3 {baseDir}/scripts/withings.py <userId> <command> [options]
```

### 1. Authentication

First-time setup for a user — generates the OAuth URL:
```bash
python3 {baseDir}/scripts/withings.py alice auth
```

After the user visits the URL and gets the authorization code:
```bash
python3 {baseDir}/scripts/withings.py alice auth YOUR_CODE_HERE
```

Repeat for each family member who needs access.

### 2. Get Weight

Retrieve the latest weight measurements:
```bash
python3 {baseDir}/scripts/withings.py alice weight
```

Returns the 5 most recent weight entries in JSON format.

**Example output:**
```json
[
  { "date": "2026-01-17T08:30:00.000Z", "weight": "75.40 kg" },
  { "date": "2026-01-16T08:15:00.000Z", "weight": "75.65 kg" }
]
```

### 3. Get Body Composition

Retrieve comprehensive body metrics (fat, muscle, bone, water, BMI):
```bash
python3 {baseDir}/scripts/withings.py alice body
```

Returns the 5 most recent body composition measurements.

**Example output:**
```json
[
  {
    "date": "2026-01-17T08:30:00.000Z",
    "weight": "75.40 kg",
    "fat_percent": "18.5%",
    "fat_mass": "13.95 kg",
    "muscle_mass": "35.20 kg",
    "bone_mass": "3.10 kg",
    "hydration": "55.2%"
  }
]
```

### 4. Get Activity

Retrieve daily activity data (steps, distance, calories):
```bash
python3 {baseDir}/scripts/withings.py alice activity
```

Optionally specify the number of days (default: 7):
```bash
python3 {baseDir}/scripts/withings.py alice activity 30
```

**Example output:**
```json
[
  {
    "date": "2026-01-17",
    "steps": 8542,
    "distance": "6.23 km",
    "calories": 2150,
    "active_calories": 450,
    "soft_activity": "45 min",
    "moderate_activity": "22 min",
    "intense_activity": "8 min"
  }
]
```

### 5. Get Sleep

Retrieve sleep data and quality:
```bash
python3 {baseDir}/scripts/withings.py alice sleep
```

Optionally specify the number of days (default: 7):
```bash
python3 {baseDir}/scripts/withings.py alice sleep 14
```

**Example output:**
```json
[
  {
    "date": "2026-01-17",
    "start": "23:15",
    "end": "07:30",
    "duration": "8h 15min",
    "deep_sleep": "1h 45min",
    "light_sleep": "4h 30min",
    "rem_sleep": "1h 30min",
    "awake": "30min",
    "sleep_score": 82
  }
]
```

## Error Handling

Common errors and how to resolve them:

| Error | Cause | Solution |
|-------|-------|----------|
| "No token found" | User not authenticated | Run `python3 scripts/withings.py <userId> auth` and follow the OAuth flow |
| "Failed to refresh token" | Token expired and refresh failed | Re-authenticate with `python3 scripts/withings.py <userId> auth` |
| "API Error Status: 401" | Invalid or expired credentials | Check your CLIENT_ID and CLIENT_SECRET, re-authenticate |
| "API Error Status: 503" | Withings API temporarily unavailable | Wait and retry later |
| Empty data | No measurements in the requested period | User needs to sync their Withings device |

## Notes

- **Multi-user:** Each family member has their own token file (`tokens-{userId}.json`)
- **Token refresh:** Tokens are automatically refreshed when they expire
- **Scopes:** Withings API scopes used: `user.metrics`, `user.activity`
- **Device support:** Data availability depends on which Withings devices the user owns
- **Body composition:** Requires a compatible smart scale (e.g., Body+, Body Comp)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "withings-family",
  "displayName": "Withings Family",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770964201285,
    "commit": "https://github.com/openclaw/skills/commit/9ad0207806573206ce2e44e9094ee7608c6bf07d"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1770881519941,
      "commit": "https://github.com/openclaw/skills/commit/4c7ebb71dceba418173e3daf7607f5de5374d7f7"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1770835430494,
      "commit": "https://github.com/openclaw/skills/commit/ad123767a1bcfc46fe8213579157086901ae783c"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770825486972,
      "commit": "https://github.com/openclaw/skills/commit/f3b8a2b0b2e6c7d78be0e51897c6d4dfdca096c3"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769376527221,
      "commit": "https://github.com/clawdbot/skills/commit/b8525a013b27210103931326602f2e49264bb73a"
    }
  ]
}
```

### scripts/withings.py

```python
#!/usr/bin/env python3
"""
Withings Health Data CLI
Supports multiple users with per-user token files.
"""

import os
import sys
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime, timedelta
import re

def _base_dir() -> Path:
    new = Path.home() / ".openclaw" / "withings-family"
    legacy = Path.home() / ".moltbot" / "withings-family"
    return legacy if legacy.exists() and not new.exists() else new

BASE_DIR = _base_dir()

# Auth: set WITHINGS_CLIENT_ID / WITHINGS_CLIENT_SECRET in environment,
# or put them in workspace/withings-family/config.json.
def _load_config_json() -> dict:
    cfg_path = BASE_DIR / 'config.json'
    if cfg_path.exists():
        import json as _json
        try:
            return _json.loads(cfg_path.read_text())
        except Exception:
            pass
    return {}

_cfg = _load_config_json()
CLIENT_ID = os.environ.get('WITHINGS_CLIENT_ID') or _cfg.get('client_id')
CLIENT_SECRET = os.environ.get('WITHINGS_CLIENT_SECRET') or _cfg.get('client_secret')
REDIRECT_URI = 'http://localhost:18081'


def _sanitize_user_id(user_id: str) -> str:
    """Sanitize user_id to prevent path traversal.

    Token files are named: tokens-<user_id>.json
    We only allow a small safe character set.
    """
    uid = (user_id or "default").strip()
    if uid == "":
        uid = "default"
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", uid):
        raise ValueError(
            f"Invalid user_id '{user_id}'. Allowed: letters/digits plus . _ - (max 64 chars)."
        )
    return uid


def get_token_file(user_id: str = 'default') -> Path:
    """Get token file path for a user."""
    uid = _sanitize_user_id(user_id)
    return BASE_DIR / f'tokens-{uid}.json'


def save_tokens(data: dict, user_id: str = 'default') -> dict:
    """Save tokens with expiry calculation."""
    expiry = time.time() + data['expires_in']
    payload = {**data, 'expiry_date': expiry}
    token_file = get_token_file(user_id)
    token_file.write_text(json.dumps(payload, indent=2))
    try:
        os.chmod(token_file, 0o600)
    except Exception:
        pass
    return payload


def post_request(endpoint, params):
    """Make a POST request to Withings API."""
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(
        f'https://wbsapi.withings.net{endpoint}',
        data=data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'}
    )
    
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read())
        if result['status'] != 0:
            raise Exception(f"API Error: {result['status']} - {result}")
        return result.get('body', result)


def get_valid_token(user_id='default'):
    """Get a valid access token, refreshing if needed."""
    token_file = get_token_file(user_id)
    
    if not token_file.exists():
        raise Exception(f"No token found for '{user_id}'. Run: python3 withings.py {user_id} auth")
    
    tokens = json.loads(token_file.read_text())
    
    # Fix expiry if it's in milliseconds instead of seconds
    if tokens['expiry_date'] > time.time() * 1000:
        tokens['expiry_date'] = tokens['expiry_date'] / 1000
        token_file.write_text(json.dumps(tokens, indent=2))
    
    # Refresh if expiring in less than 60 seconds
    if time.time() > (tokens['expiry_date'] - 60):
        print("Token expired, refreshing...", file=sys.stderr)
        new_tokens = post_request('/v2/oauth2', {
            'action': 'requesttoken',
            'grant_type': 'refresh_token',
            'client_id': CLIENT_ID,
            'client_secret': CLIENT_SECRET,
            'refresh_token': tokens['refresh_token']
        })
        tokens = save_tokens(new_tokens, user_id)
    
    return tokens['access_token']


def auth(user_id, code=None):
    """Handle OAuth flow."""
    if not code:
        params = {
            'response_type': 'code',
            'client_id': CLIENT_ID,
            'redirect_uri': REDIRECT_URI,
            'scope': 'user.metrics,user.activity',
            'state': 'init'
        }
        url = f"https://account.withings.com/oauth2_user/authorize2?{urllib.parse.urlencode(params)}"
        
        print("\n=== AUTHENTICATION REQUIRED ===")
        print(f"User: {user_id}")
        print("1. Open this link in your browser:")
        print(url)
        print("\n2. After login, you'll be redirected to an error page (this is normal).")
        print("3. Copy the code from the URL (e.g., ?code=my_code&...)")
        print(f"4. Run: python3 withings.py {user_id} auth YOUR_CODE_HERE\n")
        return
    
    tokens = post_request('/v2/oauth2', {
        'action': 'requesttoken',
        'grant_type': 'authorization_code',
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'code': code,
        'redirect_uri': REDIRECT_URI
    })
    
    save_tokens(tokens, user_id)
    print(f"Authentication successful for '{user_id}'! Tokens saved.")


def get_weight(user_id='default'):
    """Fetch recent weight measurements."""
    token = get_valid_token(user_id)
    data = post_request('/measure', {
        'action': 'getmeas',
        'access_token': token,
        'meastype': 1,  # Weight
        'category': 1
    })
    
    measures = []
    for grp in data['measuregrps']:
        date = datetime.fromtimestamp(grp['date']).isoformat()
        meas = next((m for m in grp['measures'] if m['type'] == 1), None)
        if meas:
            weight = meas['value'] * (10 ** meas['unit'])
            measures.append({
                'date': date,
                'weight': f"{weight:.2f} kg"
            })
    
    print(json.dumps(measures[:5], indent=2))


def get_body(user_id='default', limit=None):
    """Fetch body composition data."""
    token = get_valid_token(user_id)
    data = post_request('/measure', {
        'action': 'getmeas',
        'access_token': token,
        'category': 1
    })
    
    measure_types = {
        1: ('weight', 'kg', 2),
        4: ('height', 'm', 2),
        6: ('fat_percent', '%', 1),
        8: ('fat_mass', 'kg', 2),
        76: ('muscle_mass', 'kg', 2),
        77: ('hydration', '%', 1),
        88: ('bone_mass', 'kg', 2)
    }
    
    measures = []
    for grp in data['measuregrps']:
        date = datetime.fromtimestamp(grp['date']).isoformat()
        result = {'date': date}
        
        for meas in grp['measures']:
            if meas['type'] in measure_types:
                name, unit, decimals = measure_types[meas['type']]
                value = meas['value'] * (10 ** meas['unit'])
                result[name] = f"{value:.{decimals}f} {unit}"
        
        if len(result) > 1:
            measures.append(result)
    
    # Apply limit if specified (default None = all)
    if limit:
        measures = measures[:limit]
    
    print(json.dumps(measures, indent=2))


def get_activity(user_id='default', days=7):
    """Fetch activity data."""
    token = get_valid_token(user_id)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    data = post_request('/v2/measure', {
        'action': 'getactivity',
        'access_token': token,
        'startdateymd': start_date.strftime('%Y-%m-%d'),
        'enddateymd': end_date.strftime('%Y-%m-%d')
    })
    
    if not data.get('activities'):
        print("[]")
        return
    
    activities = []
    for a in data['activities']:
        activities.append({
            'date': a['date'],
            'steps': a.get('steps', 0),
            'distance': f"{(a.get('distance', 0) / 1000):.2f} km",
            'calories': a.get('calories', 0),
            'active_calories': a.get('active_calories', 0),
            'soft_activity': f"{a.get('soft', 0)} min",
            'moderate_activity': f"{a.get('moderate', 0)} min",
            'intense_activity': f"{a.get('intense', 0)} min"
        })
    
    print(json.dumps(list(reversed(activities)), indent=2))


def get_sleep(user_id='default', days=7):
    """Fetch sleep data."""
    token = get_valid_token(user_id)
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    data = post_request('/v2/sleep', {
        'action': 'getsummary',
        'access_token': token,
        'startdateymd': start_date.strftime('%Y-%m-%d'),
        'enddateymd': end_date.strftime('%Y-%m-%d')
    })
    
    if not data.get('series'):
        print("[]")
        return
    
    def format_duration(seconds):
        if not seconds:
            return '0min'
        h = seconds // 3600
        m = (seconds % 3600) // 60
        return f"{h}h {m}min" if h > 0 else f"{m}min"
    
    def format_time(timestamp):
        return datetime.fromtimestamp(timestamp).strftime('%H:%M')
    
    sleep_data = []
    for s in data['series']:
        d = s.get('data', {})
        sleep_data.append({
            'date': s['date'],
            'start': format_time(s['startdate']),
            'end': format_time(s['enddate']),
            'duration': format_duration(d.get('total_sleep_time') or d.get('durationtosleep', 0)),
            'deep_sleep': format_duration(d.get('deepsleepduration', 0)),
            'light_sleep': format_duration(d.get('lightsleepduration', 0)),
            'rem_sleep': format_duration(d.get('remsleepduration', 0)),
            'awake': format_duration(d.get('wakeupduration', 0)),
            'sleep_score': d.get('sleep_score')
        })
    
    print(json.dumps(list(reversed(sleep_data)), indent=2))


def main():
    args = sys.argv[1:]
    
    # Parse: [userId] <command> [params...]
    valid_commands = ['auth', 'weight', 'body', 'activity', 'sleep']
    
    user_id = 'default'
    command = args[0] if args else None
    params = args[1:] if args else []
    
    # If first arg is not a command, treat it as userId
    if len(args) > 1 and args[0] not in valid_commands:
        user_id = args[0]
        command = args[1]
        params = args[2:]
    
    if command == 'auth':
        auth(user_id, params[0] if params else None)
    elif command == 'weight':
        get_weight(user_id)
    elif command == 'body':
        limit = int(params[0]) if params and params[0] != 'all' else None
        get_body(user_id, limit)
    elif command == 'activity':
        days = int(params[0]) if params else 7
        get_activity(user_id, days)
    elif command == 'sleep':
        days = int(params[0]) if params else 7
        get_sleep(user_id, days)
    else:
        print("Usage: python3 withings.py [userId] <command> [params]")
        print("Commands: auth [code], weight, body [limit|all], activity [days], sleep [days]")
        print("\nExamples:")
        print("  python3 withings.py alice auth")
        print("  python3 withings.py alice auth CODE_HERE")
        print("  python3 withings.py bob weight")
        print("  python3 withings.py charlie body all")
        print("  python3 withings.py alice activity 30")


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

### scripts/withings_oauth_local.py

```python
#!/usr/bin/env python3
"""Withings OAuth helper with local callback server.

Automatically captures the OAuth code via a local HTTP server on localhost:8080.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import sys
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Optional, Tuple
import re

def _base_dir() -> Path:
    new = Path.home() / ".openclaw" / "withings-family"
    legacy = Path.home() / ".moltbot" / "withings-family"
    return legacy if legacy.exists() and not new.exists() else new

BASE_DIR = _base_dir()

# Auth: set WITHINGS_CLIENT_ID / WITHINGS_CLIENT_SECRET in environment,
# or put them in workspace/withings-family/config.json.
def _load_config_json() -> dict:
    cfg_path = BASE_DIR / 'config.json'
    if cfg_path.exists():
        import json as _json
        try:
            return _json.loads(cfg_path.read_text())
        except Exception:
            pass
    return {}

_cfg = _load_config_json()
CLIENT_ID = os.environ.get('WITHINGS_CLIENT_ID') or _cfg.get('client_id')
CLIENT_SECRET = os.environ.get('WITHINGS_CLIENT_SECRET') or _cfg.get('client_secret')
REDIRECT_URI = 'http://localhost:18081'

AUTHORIZE_URL = "https://account.withings.com/oauth2_user/authorize2"
TOKEN_URL = "https://wbsapi.withings.net/v2/oauth2"


def _sanitize_user_id(user_id: str) -> str:
    uid = (user_id or "default").strip()
    if uid == "":
        uid = "default"
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", uid):
        raise ValueError(
            f"Invalid user_id '{user_id}'. Allowed: letters/digits plus . _ - (max 64 chars)."
        )
    return uid


def get_token_file(user_id: str = 'default') -> Path:
    """Get token file path for a user."""
    uid = _sanitize_user_id(user_id)
    return BASE_DIR / f'tokens-{uid}.json'


def save_tokens(data: dict, user_id: str = 'default') -> dict:
    """Save tokens with expiry calculation."""
    expiry = time.time() + data['expires_in']
    payload = {**data, 'expiry_date': expiry}
    token_file = get_token_file(user_id)
    token_file.write_text(json.dumps(payload, indent=2))
    # Secure permissions
    try:
        os.chmod(token_file, 0o600)
    except Exception:
        pass
    return payload


def post_request(endpoint: str, params: dict) -> dict:
    """Make a POST request to Withings API."""
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(
        f'https://wbsapi.withings.net{endpoint}',
        data=data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'}
    )
    
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read())
        if result['status'] != 0:
            raise Exception(f"API Error: {result['status']} - {result}")
        return result.get('body', result)


def build_authorize_url(*, client_id: str, redirect_uri: str, scope: str, state: str) -> str:
    q = {
        'response_type': 'code',
        'client_id': client_id,
        'redirect_uri': redirect_uri,
        'scope': scope,
        'state': state,
    }
    return AUTHORIZE_URL + "?" + urllib.parse.urlencode(q)


class _CallbackHandler(BaseHTTPRequestHandler):
    server_version = "withings-oauth-local/1.0"

    def do_GET(self) -> None:  # noqa: N802
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)

        self.server._last_path = parsed.path  # type: ignore[attr-defined]
        self.server._last_qs = qs  # type: ignore[attr-defined]

        code = (qs.get("code") or [None])[0]
        state = (qs.get("state") or [None])[0]
        err = (qs.get("error") or [None])[0]

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()

        if err:
            self.wfile.write(f"OAuth error: {err}\n".encode("utf-8"))
        elif code:
            self.wfile.write(b"OK. You can close this tab.\n")
        else:
            self.wfile.write(b"No code received.\n")

        # Stop the server after first callback.
        self.server._done = True  # type: ignore[attr-defined]

    def log_message(self, fmt: str, *args) -> None:
        # Quiet by default.
        return


def run_callback_server(host: str, port: int, timeout_s: int) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    httpd = HTTPServer((host, port), _CallbackHandler)
    httpd._done = False  # type: ignore[attr-defined]
    httpd._last_path = None  # type: ignore[attr-defined]
    httpd._last_qs = None  # type: ignore[attr-defined]

    started = time.time()
    while True:
        httpd.handle_request()
        if getattr(httpd, "_done", False):
            qs = getattr(httpd, "_last_qs", {}) or {}
            code = (qs.get("code") or [None])[0]
            state = (qs.get("state") or [None])[0]
            err = (qs.get("error") or [None])[0]
            return code, state, err

        if time.time() - started > timeout_s:
            return None, None, "timeout"


def main() -> int:
    ap = argparse.ArgumentParser(description="Withings OAuth local callback helper")
    ap.add_argument("user_id", help="User ID (e.g. alice, bob, charlie)")
    ap.add_argument("--timeout", type=int, default=300, help="Seconds to wait for callback")
    ap.add_argument("--port", type=int, default=18081, help="Callback server port")

    args = ap.parse_args()

    if not CLIENT_ID or not CLIENT_SECRET:
        print("Missing WITHINGS_CLIENT_ID or WITHINGS_CLIENT_SECRET. Set in environment or config.json.", file=sys.stderr)
        return 2

    state = secrets.token_hex(16)
    url = build_authorize_url(
        client_id=CLIENT_ID,
        redirect_uri=REDIRECT_URI,
        scope="user.metrics,user.activity",
        state=state,
    )

    print(f"User: {args.user_id}")
    print("\nOpen this URL in your browser:")
    print(url)
    print(f"\nWaiting for redirect on: localhost:{args.port}")

    code, got_state, err = run_callback_server("localhost", args.port, args.timeout)

    if err and err != "timeout":
        print(f"OAuth error: {err}", file=sys.stderr)
        return 3
    if err == "timeout":
        print("Timed out waiting for callback.", file=sys.stderr)
        return 4
    if not code:
        print("No code received.", file=sys.stderr)
        return 5
    if got_state != state:
        print("State mismatch (possible CSRF / wrong browser session). Aborting.", file=sys.stderr)
        return 6

    print("\nReceived authorization code.")
    print("Exchanging code for tokens...")

    # Exchange code for tokens
    tokens = post_request('/v2/oauth2', {
        'action': 'requesttoken',
        'grant_type': 'authorization_code',
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'code': code,
        'redirect_uri': REDIRECT_URI,
    })

    # Save tokens
    save_tokens(tokens, args.user_id)

    print(f"\n✓ Authentication successful for '{args.user_id}'!")
    print(f"Tokens saved to: {get_token_file(args.user_id)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

