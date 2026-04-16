---
name: apple-watch
description: |
  Apple Watch health data sync via Health Auto Export app.
  Use when querying sleep, heart rate, steps, workouts, or any health metrics.
  Also use when setting up or troubleshooting the health data pipeline.
metadata: {"openclaw":{"requires":{"bins":["python"]}}}
---

# Agent Instructions

This skill has TWO parts: PC setup (automated) and Phone setup (requires user action).
Do NOT just run setup.py and say "done". You MUST walk the user through the full flow.

## Before setup: confirm prerequisites with user

Ask the user to confirm ALL of these before proceeding:

- [ ] Do you have an Apple Watch?
- [ ] Do you have an iPhone paired with it?
- [ ] Have you installed [Health Auto Export](https://apps.apple.com/us/app/health-auto-export-json-csv/id1115567069) app?
- [ ] Are your iPhone and PC on the same Wi-Fi?

If any is missing, help them resolve it first. Do NOT run setup.py until all are confirmed.

## Setup flow

### Step 1: Run setup.py
Run `python scripts/setup.py` - generates server, dashboard, API key, and phone templates.
setup.py does NOT start the server. You must start it yourself in step 2.

### Step 2: Start server as a persistent background service

The server MUST run independently of any agent session. Do NOT start it in an exec session
that will get killed by heartbeat or session recycling.

**Windows** - register as a startup task:
```powershell
$action = New-ScheduledTaskAction -Execute "pythonw.exe" -Argument "server.py" -WorkingDirectory "<health-sync-dir>"
$trigger = New-ScheduledTaskTrigger -AtLogon
Register-ScheduledTask -TaskName "HealthSyncServer" -Action $action -Trigger $trigger -RunLevel Highest -Force
Start-ScheduledTask -TaskName "HealthSyncServer"
```

**macOS** - use launchd plist:
```bash
cat > ~/Library/LaunchAgents/com.health-sync.server.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.health-sync.server</string>
  <key>ProgramArguments</key><array>
    <string>python3</string><string>server.py</string>
  </array>
  <key>WorkingDirectory</key><string>HEALTH_SYNC_DIR</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>HEALTH_SYNC_DIR/server.log</string>
  <key>StandardErrorPath</key><string>HEALTH_SYNC_DIR/server.log</string>
</dict>
</plist>
EOF
# replace HEALTH_SYNC_DIR with actual path, then:
launchctl load ~/Library/LaunchAgents/com.health-sync.server.plist
```

**Quick start (if you just need it running now, not persistent):**
```bash
# Windows
start /B pythonw.exe server.py
# macOS / Linux
nohup python3 server.py > server.log 2>&1 &
```

Before starting, kill anything already on port 3001:
```powershell
# Windows
(Get-NetTCPConnection -LocalPort 3001 -State Listen -ErrorAction SilentlyContinue).OwningProcess | ForEach-Object { Stop-Process -Id $_ -Force }
```
```bash
# macOS / Linux
lsof -ti:3001 | xargs kill -9 2>/dev/null
```

Verify it's running:
```bash
curl.exe -s -H "api-key: <key>" http://localhost:3001/api/summary
```
Note: on Windows use `curl.exe` (not `curl` which is a PowerShell alias for Invoke-WebRequest).

### Step 3: Phone side (YOU MUST GUIDE THE USER STEP by STEP，once confirm one step is ready then move on to the another)
After server is running, walk the user through phone configuration.
Read the API key from .env.json first - you will need to tell the user. SEND THE FILE TO USER.

1. Send the template JSON from `templates/` to the user's iPhone. If your IM channel supports file attachments, send the file directly. Otherwise, paste the key settings as text.
2. Tell the user to open the file on iPhone to import into Health Auto Export. SEND `tutorial_imgs/step1.png` with your message TO USER
   - This auto-fills URL, metrics, format, and sync settings.
3. **CRITICAL**: Tell the user to manually add the API key header after import. SEND `tutorial_imgs/step2.png`.with your message TO USER
   - Open the imported automation -> scroll to Headers -> tap "Add Header"
   - Key (left field): `api-key`
   - Value (right field): the API key from .env.json
   - Template import does NOT set headers. The user MUST do this step manually.(format: Key：xxx, Value：sk-xxx)
4. Tell the user to tap "Manual Export" to test. SEND `tutorial_imgs/step3.png`with your message TO USER
5. Verify data arrives: check /api/summary or /dashboard.
6. Only after data is confirmed arriving, tell the user setup is complete.

Fallback: if the user is confused by the template import flow, fall back to fully manual setup (Automations -> + -> REST API -> enter URL and header by hand). Only use this fallback when necessary.

### If already set up
If server.py and .env.json already exist:
1. Check if server is running on port 3001.
2. If running, check if data is flowing (/api/summary).
3. If yes, skip setup. If no, troubleshoot (server running? correct API key? phone on same WiFi?).

## Querying health data for the user

When the user asks about their health (sleep, heart rate, steps, etc.):

1. Read the API key from .env.json.
2. Query the API using `curl.exe` (NOT `curl` on Windows):
```bash
curl.exe -s -H "api-key: <KEY>" "http://localhost:3001/api/latest/metrics/sleep_analysis?n=3"
curl.exe -s -H "api-key: <KEY>" "http://localhost:3001/api/latest/metrics/heart_rate?n=5"
curl.exe -s -H "api-key: <KEY>" http://localhost:3001/api/summary
```
3. Summarize the data in a readable format for the user.

## Dashboard screenshots

When the user wants to see their health stats visually, or you want to proactively show a summary:
1. Open http://localhost:3001/dashboard in a browser or take a screenshot.
2. The dashboard shows cards for each metric with latest values and record counts.
3. Screenshot the dashboard and send it to the user as a visual health summary.

## Heartbeat integration

You can use your native heartbeat capability to periodically check the user's health data (e.g. detect wake-up, monitor heart rate). Add health check tasks to HEARTBEAT.md.

Example HEARTBEAT.md entry:
```markdown
## Health Check
- Query: curl.exe -s -H "api-key: <KEY>" "http://localhost:3001/api/latest/metrics/sleep_analysis?n=1"
- Query: curl.exe -s -H "api-key: <KEY>" "http://localhost:3001/api/latest/metrics/heart_rate?n=1"
- If sleep ended within last 2 hours: send wake-up greeting with sleep duration
- If no data or server not responding: reply HEARTBEAT_OK (do NOT try to restart server)
```

IMPORTANT for heartbeat:
- Use `curl.exe` not `curl` on Windows (avoid PowerShell alias issues).
- Do NOT start/restart the server from heartbeat. Server should be a persistent background service.
- Keep heartbeat health checks lightweight: 1-2 API calls max per heartbeat.

# Health Sync

Sync Apple Watch health data to your PC in real time.

## What you need

**Hardware:**
- Apple Watch (any model with watchOS 9+)
- iPhone (paired with the Apple Watch)
- A PC/Mac on the same Wi-Fi as your iPhone

**Software (phone side):**
- [Health Auto Export](https://apps.apple.com/us/app/health-auto-export-json-csv/id1115567069) app ($24.99 lifetime, one-time purchase)
  - This is the bridge: it reads Apple HealthKit data and pushes it over HTTP to your server
  - Free tier only does manual export; Premium enables automatic background sync

**Software (PC side):**
- Python 3.8+ (that's it, setup handles the rest)

## How it works

```
Apple Watch -> iPhone HealthKit -> Health Auto Export app -> HTTP POST -> Python server -> JSONL files
```

Your iPhone periodically sends health data as JSON to a lightweight Python server running on your PC.
The server stores everything as append-only JSONL files, queryable via REST API.

## One Click Setup

```bash
python scripts/setup.py
```

No git account needed. No Docker needed. Flask is auto-installed if missing.

Setup will:
1. Auto-install flask (if not already installed)
2. Generate a random API key -> .env.json (gitignored)
3. Download upstream repo (reference + optional Grafana dashboards)
4. Generate lightweight Python server
5. Generate web dashboard
6. Let you pick data types, generate phone automation templates
7. Print step-by-step phone configuration

## Phone Setup (after running setup.py)

1. Send the template JSON from `templates/` to your iPhone (AirDrop, email, etc.)
2. Open the file on iPhone -> import into Health Auto Export
   - This sets URL, metrics, format, sync interval etc. automatically
3. **Manually add the API key header** (template import does NOT set headers):
   - Open the imported automation -> scroll to Headers -> tap "Add Header"
   - Key (left field): `api-key`
   - Value (right field): your API key from `.env.json` (setup.py prints this)
4. Tap **Manual Export** to test
5. Check http://localhost:3001/dashboard for data

## Keep server running

The server must stay running to receive data from your phone.

**Windows** - scheduled task (survives reboot):
```powershell
$action = New-ScheduledTaskAction -Execute "pythonw.exe" -Argument "server.py" -WorkingDirectory "<health-sync-dir>"
$trigger = New-ScheduledTaskTrigger -AtLogon
Register-ScheduledTask -TaskName "HealthSyncServer" -Action $action -Trigger $trigger -RunLevel Highest -Force
```

**macOS** - launchd (survives reboot):
```bash
# create plist at ~/Library/LaunchAgents/com.health-sync.server.plist
# see Agent Instructions section for full plist template
launchctl load ~/Library/LaunchAgents/com.health-sync.server.plist
```

**Quick (non-persistent):**
```bash
# Windows
start /B pythonw.exe server.py
# macOS / Linux
nohup python3 server.py > server.log 2>&1 &
```

## Directory Structure

```
health-sync/
  SKILL.md           <- this file
  scripts/setup.py   <- one click setup
  server.py          <- receiver server (generated)
  dashboard.html     <- web dashboard (generated)
  .env.json          <- API key (auto-generated, gitignored)
  .gitignore         <- ignores .env.json, data/, upstream/
  data/              <- received health data
    metrics/         <- heart_rate.jsonl, sleep_analysis.jsonl, ...
    workouts/        <- workouts.jsonl
  templates/         <- phone automation config JSONs (importable)
  upstream/          <- original repo (Grafana dashboards, Docker setup)
```

## Server

```bash
python server.py
```

- Receives JSON POST on port 3001
- Dashboard at http://localhost:3001/dashboard
- API key: auto-generated on first setup, stored in .env.json

## Query data

API key is in .env.json (generated by setup.py). Use `curl.exe` on Windows:

```bash
# get your api key
python -c "import json; print(json.load(open('.env.json'))['api_key'])"

# summary of all data
curl.exe -s -H "api-key: YOUR_KEY" http://localhost:3001/api/summary

# latest N records
curl.exe -s -H "api-key: YOUR_KEY" "http://localhost:3001/api/latest/metrics/sleep_analysis?n=5"
curl.exe -s -H "api-key: YOUR_KEY" "http://localhost:3001/api/latest/metrics/heart_rate?n=10"
curl.exe -s -H "api-key: YOUR_KEY" "http://localhost:3001/api/latest/metrics/step_count?n=10"
```

## Key metrics

- sleep_analysis (sleep start/end, deep/rem/core/awake)
- heart_rate (min/avg/max bpm)
- resting_heart_rate
- step_count
- active_energy / basal_energy_burned
- heart_rate_variability
- blood_oxygen_saturation
- time_in_daylight
- headphone_audio_exposure

## Visualization

- Dashboard: http://localhost:3001/dashboard (auto-refresh every 30s, dark theme, card layout)
- Can screenshot the dashboard to send to user as visual health summary
- Grafana (optional, heavy): see upstream/README.md (requires Docker + MongoDB)

## Limitations

- iPhone must be unlocked for background auto-sync (iOS restriction)
- Phone and PC must be on the same Wi-Fi / LAN
- Server must be running on PC to receive data
- Health Auto Export Premium required for automatic sync ($24.99 lifetime), but they have a trail version

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lainnet-42",
  "slug": "apple-watch",
  "displayName": "Apple Watch Health Sync",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771475186543,
    "commit": "https://github.com/openclaw/skills/commit/4b462c47b944857b2e3fae4e55d4354f025c5cef"
  },
  "history": []
}
```

### scripts/setup.py

```python
"""
Health Auto Export one-click setup.

Usage:
    python setup.py

No git required. No Docker required.
Everything stays in the health-sync skill directory.
"""

import json
import os
import re
import sys
import socket
import subprocess
import base64
import secrets
import urllib.request
import zipfile
import io
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "data"
TEMPLATE_DIR = SKILL_DIR / "templates"
SERVER_SCRIPT = SKILL_DIR / "server.py"
DASHBOARD_FILE = SKILL_DIR / "dashboard.html"
UPSTREAM_DIR = SKILL_DIR / "upstream"
CONFIG_FILE = SKILL_DIR / ".env.json"
REPO_URL = "https://github.com/HealthyApps/health-auto-export-server"
REPO_ZIP = "https://github.com/HealthyApps/health-auto-export-server/archive/refs/heads/main.zip"
PORT = 3001


def load_config():
    """Load or generate config. API key stored in .env.json (gitignored)."""
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    api_key = "sk-health-" + secrets.token_hex(16)
    config = {"api_key": api_key}
    CONFIG_FILE.write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"  Generated new API key -> .env.json")
    return config


def ensure_flask():
    """Install flask if not present."""
    try:
        import flask  # noqa: F401
    except ImportError:
        print("  Flask not found, installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
        print("  Flask installed.")


def get_lan_ip():
    # Windows: ipconfig
    if sys.platform == "win32":
        try:
            out = subprocess.check_output(["ipconfig"], text=False).decode("gbk", errors="ignore")
            ips = re.findall(r"192\.168\.\d+\.\d+", out)
            if ips:
                return ips[0]
        except Exception:
            pass
    # macOS / Linux: ip or ifconfig
    else:
        for cmd in [["ip", "-4", "addr"], ["ifconfig"]]:
            try:
                out = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL)
                ips = re.findall(r"192\.168\.\d+\.\d+", out)
                if ips:
                    return ips[0]
            except (FileNotFoundError, subprocess.CalledProcessError):
                continue
    # universal fallback: UDP socket trick
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        if not ip.startswith("198.18"):
            return ip
    except Exception:
        pass
    return "YOUR_LAN_IP"


DATA_TYPES = {
    "1": {
        "label": "Health Metrics (all)",
        "key": "healthMetrics",
        "includeHealthMetrics": True,
        "includeWorkouts": False,
        "metrics": [
            "Heart Rate", "Resting Heart Rate", "Heart Rate Variability",
            "Sleep Analysis", "Blood Oxygen Saturation", "Respiratory Rate",
            "Step Count", "Walking + Running Distance", "Flights Climbed",
            "Active Energy", "Basal Energy Burned", "Apple Exercise Time",
            "Apple Stand Hour", "Apple Stand Time", "Apple Move Time",
            "Walking Speed", "Walking Step Length", "Walking Asymmetry Percentage",
            "Walking Double Support Percentage", "Walking Heart Rate Average",
            "VO2 Max", "Body Temperature", "Apple Sleeping Wrist Temperature",
            "Headphone Audio Exposure", "Environmental Audio Exposure",
            "Time in Daylight", "Breathing Disturbances",
            "Weight & Body Mass", "Body Fat Percentage", "Body Mass Index",
            "Lean Body Mass", "Height",
            "Blood Pressure", "Blood Glucose",
            "Caffeine", "Dietary Energy", "Protein", "Carbohydrates",
            "Total Fat", "Dietary Water",
            "Physical Effort", "Mindful Minutes",
        ],
    },
    "2": {
        "label": "Sleep only",
        "key": "healthMetrics",
        "includeHealthMetrics": True,
        "includeWorkouts": False,
        "metrics": [
            "Sleep Analysis", "Heart Rate", "Resting Heart Rate",
            "Heart Rate Variability", "Blood Oxygen Saturation",
            "Respiratory Rate", "Apple Sleeping Wrist Temperature",
            "Breathing Disturbances",
        ],
    },
    "3": {
        "label": "Heart & Vitals",
        "key": "healthMetrics",
        "includeHealthMetrics": True,
        "includeWorkouts": False,
        "metrics": [
            "Heart Rate", "Resting Heart Rate", "Heart Rate Variability",
            "Blood Oxygen Saturation", "Blood Pressure", "Respiratory Rate",
            "Body Temperature", "VO2 Max",
        ],
    },
    "4": {
        "label": "Activity & Fitness",
        "key": "healthMetrics",
        "includeHealthMetrics": True,
        "includeWorkouts": False,
        "metrics": [
            "Step Count", "Walking + Running Distance", "Flights Climbed",
            "Active Energy", "Basal Energy Burned", "Apple Exercise Time",
            "Apple Stand Hour", "Walking Speed", "Walking Step Length",
            "Physical Effort", "VO2 Max",
        ],
    },
    "5": {
        "label": "Workouts",
        "key": "workouts",
        "includeHealthMetrics": False,
        "includeWorkouts": True,
        "metrics": [],
    },
}


def step_upstream():
    """Clone or download upstream repo for reference + Grafana dashboards."""
    if UPSTREAM_DIR.exists():
        print("  [skip] upstream/ already exists")
        return

    # try git first
    try:
        subprocess.run(["git", "--version"], capture_output=True, check=True)
        has_git = True
    except (FileNotFoundError, subprocess.CalledProcessError):
        has_git = False

    if has_git:
        print(f"  git clone -> upstream/")
        env = os.environ.copy()
        for k in ["https_proxy", "http_proxy", "HTTPS_PROXY", "HTTP_PROXY"]:
            env.pop(k, None)
        result = subprocess.run(
            ["git", "clone", REPO_URL, str(UPSTREAM_DIR)],
            env=env,
        )
        if result.returncode == 0:
            print("  done")
            return
        print("  git clone failed, trying zip download...")

    # fallback: download zip
    print(f"  Downloading zip (no git needed)...")
    try:
        # bypass proxy for github download
        no_proxy_handler = urllib.request.ProxyHandler({})
        opener = urllib.request.build_opener(no_proxy_handler)
        req = urllib.request.Request(REPO_ZIP)
        with opener.open(req, timeout=30) as resp:
            zip_data = resp.read()
        with zipfile.ZipFile(io.BytesIO(zip_data)) as zf:
            UPSTREAM_DIR.mkdir(parents=True, exist_ok=True)
            for member in zf.namelist():
                # strip top-level dir (health-auto-export-server-main/)
                parts = member.split("/", 1)
                if len(parts) < 2 or not parts[1]:
                    continue
                target = UPSTREAM_DIR / parts[1]
                if member.endswith("/"):
                    target.mkdir(parents=True, exist_ok=True)
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(zf.read(member))
        print("  done")
    except Exception as e:
        print(f"  [warn] download failed: {e}")
        print("  Not critical - upstream repo is only for Grafana dashboards reference")


def step_server(api_key):
    if SERVER_SCRIPT.exists():
        print(f"  [skip] server.py exists")
        return

    print("  Writing server.py ...")
    code = '''import json
from datetime import datetime
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
CONFIG_FILE = BASE_DIR / ".env.json"
DASHBOARD_FILE = BASE_DIR / "dashboard.html"


def get_api_key():
    if CONFIG_FILE.exists():
        cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        return cfg.get("api_key", "")
    return ""


@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type, api-key"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


def check_auth():
    return request.headers.get("api-key", "") == get_api_key()


def save_json(category, name, records):
    category_dir = DATA_DIR / category
    category_dir.mkdir(exist_ok=True)
    filepath = category_dir / f"{name}.jsonl"
    with open(filepath, "a", encoding="utf-8") as f:
        for record in records:
            record["_received_at"] = datetime.now().isoformat()
            f.write(json.dumps(record, default=str, ensure_ascii=False) + "\\n")
    return len(records)


@app.route("/api/data", methods=["POST"])
def ingest():
    if not check_auth():
        return jsonify({"error": "unauthorized"}), 401
    body = request.json
    if not body or "data" not in body:
        return jsonify({"error": "no data"}), 400
    data = body["data"]
    result = {}
    for metric in data.get("metrics", []):
        name = metric.get("name", "unknown").lower().replace(" ", "_")
        records = metric.get("data", [])
        for r in records:
            r["_metric_name"] = metric.get("name")
            r["_units"] = metric.get("units", "")
        count = save_json("metrics", name, records)
        result[name] = {"success": True, "count": count}
    workouts = data.get("workouts", [])
    if workouts:
        count = save_json("workouts", "workouts", workouts)
        result["workouts"] = {"success": True, "count": count}
    return jsonify(result), 200


@app.route("/api/latest/<category>/<name>", methods=["GET"])
def get_latest(category, name):
    if not check_auth():
        return jsonify({"error": "unauthorized"}), 401
    filepath = DATA_DIR / category / f"{name}.jsonl"
    if not filepath.exists():
        return jsonify({"error": "not found"}), 404
    n = int(request.args.get("n", 10))
    lines = filepath.read_text(encoding="utf-8").strip().split("\\n")
    latest = [json.loads(line) for line in lines[-n:]]
    return jsonify(latest), 200


@app.route("/api/summary", methods=["GET"])
def summary():
    if not check_auth():
        return jsonify({"error": "unauthorized"}), 401
    result = {}
    for category_dir in DATA_DIR.iterdir():
        if not category_dir.is_dir():
            continue
        category = category_dir.name
        result[category] = {}
        for f in category_dir.glob("*.jsonl"):
            lines = f.read_text(encoding="utf-8").strip().split("\\n")
            last = json.loads(lines[-1]) if lines and lines[0] else None
            result[category][f.stem] = {
                "total_records": len(lines),
                "last_record": last
            }
    return jsonify(result), 200


@app.route("/dashboard", methods=["GET"])
def dashboard():
    if DASHBOARD_FILE.exists():
        return DASHBOARD_FILE.read_text(encoding="utf-8"), 200, {"Content-Type": "text/html"}
    return "dashboard.html not found - run setup.py first", 404


if __name__ == "__main__":
    api_key = get_api_key()
    if not api_key:
        print("ERROR: .env.json not found. Run setup.py first.")
        exit(1)
    print(f"Health data server on http://0.0.0.0:''' + str(PORT) + '''")
    print(f"Dashboard: http://localhost:''' + str(PORT) + '''/dashboard")
    print(f"API key: {api_key}")
    print(f"Data dir: {DATA_DIR}")
    app.run(host="0.0.0.0", port=''' + str(PORT) + ''')
'''
    SERVER_SCRIPT.write_text(code, encoding="utf-8")
    print(f"  Written: {SERVER_SCRIPT}")


def step_dashboard(api_key):
    if DASHBOARD_FILE.exists():
        print(f"  [skip] dashboard.html exists")
        return

    print("  Writing dashboard.html ...")
    html = '''<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Health Dashboard</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0a0a0a;color:#e0e0e0;font:14px/1.5 -apple-system,system-ui,sans-serif;padding:20px}
h1{font-size:20px;margin-bottom:16px;color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px}
.card{background:#161616;border:1px solid #222;border-radius:10px;padding:16px}
.card h2{font-size:14px;color:#888;margin-bottom:8px;text-transform:uppercase;letter-spacing:0.5px}
.card .value{font-size:28px;font-weight:700;color:#fff}
.card .unit{font-size:13px;color:#666;margin-left:4px}
.card .time{font-size:11px;color:#555;margin-top:4px}
.status{margin-bottom:16px;font-size:12px;color:#555}
.status.ok{color:#4caf50}
.status.err{color:#f44336}
#refresh{background:#222;border:1px solid #333;color:#fff;padding:6px 14px;border-radius:6px;cursor:pointer;font-size:12px;margin-bottom:16px}
</style>
<h1>Health Dashboard</h1>
<div class="status" id="status">loading...</div>
<button id="refresh" onclick="load()">refresh</button>
<div class="grid" id="grid"></div>
<script>
const API='http://localhost:''' + str(PORT) + '''';
const KEY=''' + json.dumps(api_key) + ''';
const IMPORTANT=['sleep_analysis','heart_rate','resting_heart_rate','step_count',
'active_energy','walking_running_distance','heart_rate_variability',
'blood_oxygen_saturation','respiratory_rate','basal_energy_burned',
'headphone_audio_exposure','time_in_daylight','walking_speed'];
async function api(path){const r=await fetch(API+path,{headers:{'api-key':KEY}});return r.json();}
function fmt(d){if(!d)return'-';const s=String(d);const m=s.match(/(\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2})/);return m?m[1]:s.slice(0,16);}
function renderCard(name,info){
const last=info.last_record||{};let val='-';let unit=last._units||'';
if(last.qty!==undefined)val=Math.round(last.qty*100)/100;
else if(last.Avg!==undefined)val=last.Min+'-'+last.Avg+'-'+last.Max;
else if(last.sleepStart!==undefined){val=Math.round(((last.core||0)+(last.rem||0)+(last.deep||0))/6)/10;unit='hrs';}
return '<div class="card"><h2>'+name.replace(/_/g,' ')+'</h2><div class="value">'+val+'<span class="unit">'+unit+'</span></div><div class="time">'+fmt(last.date)+' | '+info.total_records+' records</div></div>';}
async function load(){
const st=document.getElementById('status'),grid=document.getElementById('grid');
try{const data=await api('/api/summary');const m=data.metrics||{};let h='';
for(const n of IMPORTANT){if(m[n])h+=renderCard(n,m[n]);}
for(const[n,i]of Object.entries(m)){if(!IMPORTANT.includes(n))h+=renderCard(n,i);}
for(const[n,i]of Object.entries(data.workouts||{})){h+=renderCard('workout: '+n,i);}
grid.innerHTML=h;st.className='status ok';st.textContent='connected | '+new Date().toLocaleTimeString();
}catch(e){st.className='status err';st.textContent='error: '+e.message;grid.innerHTML='';}}
load();setInterval(load,30000);
</script>'''
    DASHBOARD_FILE.write_text(html, encoding="utf-8")
    print(f"  Written: {DASHBOARD_FILE}")


def make_template(name, data_type, lan_ip, api_key):
    headers_b64 = base64.b64encode(json.dumps([{"api-key": api_key}]).encode()).decode()
    return {
        "includeSymptoms": False,
        "notifyOnUpdate": True,
        "workoutTypes": [],
        "metrics": data_type["metrics"],
        "exportAggregation": "Minutes",
        "includeWorkouts": data_type.get("includeWorkouts", False),
        "includeHeartRateNotifications": False,
        "includeHealthMetrics": data_type.get("includeHealthMetrics", False),
        "includeWorkoutMetadata": True,
        "exportDataType": data_type["key"],
        "notifyWhenRun": True,
        "name": name,
        "aggregateData": True,
        "batchRequests": True,
        "aggregateSleep": True,
        "exportFileLength": "day",
        "exportVersion": "ExportVersion.v2",
        "exportDestination": "restApi",
        "workoutsMetadaInterval": "minutes",
        "includeECG": False,
        "syncCadenceInterval": "hours",
        "headers": headers_b64,
        "includeStateOfMind": False,
        "requestTimeout": 60,
        "metadata": {},
        "includeRoutes": True,
        "syncCadenceNumber": 1,
        "exportPeriod": "Since Last Sync",
        "convertToGoogleSheet": False,
        "exportFormat": "JSON",
        "urlString": f"http://{lan_ip}:{PORT}/api/data",
    }


def step_templates(lan_ip, api_key):
    print()
    print("  Data types:")
    for k, v in DATA_TYPES.items():
        print(f"    [{k}] {v['label']}")
    print()
    print("  Select (comma separated, e.g. 1,5):")
    print("  Enter for [1] Health Metrics (all):")

    choice = input("  > ").strip() or "1"
    TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)

    for sel in [c.strip() for c in choice.split(",")]:
        if sel not in DATA_TYPES:
            print(f"  Unknown: {sel}, skip")
            continue
        dt = DATA_TYPES[sel]
        name = f"claw-{dt['key']}" if sel != "5" else "claw-workouts"
        filepath = TEMPLATE_DIR / f"hae_export_{name}.json"
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(make_template(name, dt, lan_ip, api_key), f, indent=2, ensure_ascii=False)
        print(f"  Generated: {filepath}")


def step_gitignore():
    gitignore = SKILL_DIR / ".gitignore"
    if gitignore.exists():
        content = gitignore.read_text(encoding="utf-8")
        needed = []
        for entry in [".env.json", "data/", "upstream/"]:
            if entry not in content:
                needed.append(entry)
        if needed:
            with open(gitignore, "a", encoding="utf-8") as f:
                f.write("\n" + "\n".join(needed) + "\n")
    else:
        gitignore.write_text(".env.json\ndata/\nupstream/\n", encoding="utf-8")


def main():
    print()
    print("=" * 56)
    print("  Health Auto Export - One Click Setup")
    print("=" * 56)
    print()
    print("  Before you start, make sure you have:")
    print()
    print("    [Hardware]")
    print("      - Apple Watch (watchOS 9+)")
    print("      - iPhone (paired with the watch)")
    print("      - PC/Mac on the same Wi-Fi as the iPhone")
    print()
    print("    [Phone App]")
    print("      - Health Auto Export (iOS)")
    print("        https://apps.apple.com/us/app/health-auto-export-json-csv/id1115567069")
    print("        Premium required for auto-sync ($24.99 lifetime)")
    print()
    print("  Press Enter to continue (or Ctrl+C to quit)... ", end="")
    input()

    ensure_flask()
    config = load_config()
    api_key = config["api_key"]
    lan_ip = get_lan_ip()

    print()
    print(f"  Skill dir:   {SKILL_DIR}")
    print(f"  LAN IP:      {lan_ip}")
    print(f"  Server:      http://{lan_ip}:{PORT}/api/data")
    print(f"  Dashboard:   http://localhost:{PORT}/dashboard")
    print(f"  API Key:     {api_key}")
    print()

    step_gitignore()

    print("[1/4] Download upstream repo (Grafana dashboards reference)")
    step_upstream()
    print()
    print("[2/4] Setup server (Python only, no Docker)")
    step_server(api_key)
    print()
    print("[3/4] Generate dashboard")
    step_dashboard(api_key)
    print()
    print("[4/4] Generate automation templates")
    step_templates(lan_ip, api_key)

    print()
    print("  " + "=" * 46)
    print("  SETUP COMPLETE")
    print()
    print("  Structure:")
    print(f"    {SKILL_DIR}/")
    print(f"      server.py        <- run this")
    print(f"      dashboard.html   <- or http://localhost:{PORT}/dashboard")
    print(f"      data/            <- received health data")
    print(f"      templates/       <- phone automation configs")
    print(f"      upstream/        <- original repo (Grafana etc)")
    print(f"      scripts/setup.py <- this script")
    print(f"      SKILL.md         <- agent docs")
    print(f"      .env.json        <- API key (auto-generated, gitignored)")
    print()
    print("  Phone setup (Health Auto Export app):")
    print()
    print(f"    1. Send templates/hae_export_*.json to iPhone (AirDrop, email, etc)")
    print(f"    2. Open the file on iPhone -> auto-imports into app")
    print(f"    3. IMPORTANT: manually add API key header after import:")
    print(f"         Open automation -> Headers -> Add Header")
    print(f"         Key:   api-key")
    print(f"         Value: {api_key}")
    print(f"    4. Tap 'Manual Export' to test")
    print(f"    5. Check http://localhost:{PORT}/dashboard")
    print()

    print(f"  Next: start the server separately:")
    print(f"    python server.py")
    print()


if __name__ == "__main__":
    main()
```

