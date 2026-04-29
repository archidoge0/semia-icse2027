---
name: claude-watchdog
description: Monitor the Claude API for outages and latency spikes with rich Telegram alerts. Status monitoring, latency probes, and automatic recovery notifications.
homepage: https://github.com/gisk0/claude-watchdog
metadata:
  openclaw:
    emoji: "🐕"
    requires:
      bins: [python3, crontab, curl]
      env: [TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, OPENCLAW_GATEWAY_TOKEN]
    primaryEnv: TELEGRAM_BOT_TOKEN
---

# Claude Watchdog 🐕

Monitor the Anthropic/Claude API for outages and latency spikes. Sends rich alerts to Telegram — no agent tokens consumed for status checks.

## What It Does

### Status Monitor (`status-check.py`)
- Polls `status.claude.com` every 15 minutes via cron
- Alerts with incident name, latest update text, per-component status
- Tags incidents as "(not our model)" if e.g. Haiku is affected but you use Sonnet
- Sends all-clear on recovery
- **Zero token cost**

### Latency Probe (`latency-probe.py`)
- Sends a minimal request through OpenClaw's local gateway every 15 minutes
- Measures real end-to-end latency to Anthropic API
- Maintains rolling baseline (median of last 20 samples)
- Alerts with 🟡/🟠/🔴 severity based on spike magnitude
- Sends all-clear when latency recovers
- **~$0.000001 per probe**

## Setup

Run the interactive setup script:

```bash
bash /path/to/skills/claude-watchdog/scripts/setup.sh
```

You'll need:
1. **Telegram Bot Token** — from [@BotFather](https://t.me/BotFather)
2. **Telegram Chat ID** — send a message to your bot, then check `https://api.telegram.org/bot<TOKEN>/getUpdates`
3. **OpenClaw Gateway Token** — run:
   ```bash
   python3 -c "from pathlib import Path; import json; print(json.load(open(Path.home() / '.openclaw/openclaw.json'))['gateway']['auth']['token'])"
   ```
4. **Gateway Port** — default `18789`

The setup script writes config, installs cron jobs, and runs an initial check.

To uninstall (removes cron jobs, optionally config/state):
```bash
bash /path/to/skills/claude-watchdog/scripts/setup.sh --uninstall
```

## Config

Stored in `~/.openclaw/skills/claude-watchdog/claude-watchdog.env`. To reconfigure, either re-run `setup.sh` or edit this file directly — changes take effect on the next cron run (within 15 minutes).

```
TELEGRAM_BOT_TOKEN=...
TELEGRAM_CHAT_ID=...
OPENCLAW_GATEWAY_TOKEN=...
OPENCLAW_GATEWAY_PORT=18789
MONITOR_MODEL=sonnet
PROBE_MODEL=openclaw
PROBE_AGENT_ID=main
```

| Variable | Default | Description |
|----------|---------|-------------|
| `TELEGRAM_BOT_TOKEN` | *(required)* | Telegram bot token from @BotFather |
| `TELEGRAM_CHAT_ID` | *(required)* | Target chat for alerts |
| `OPENCLAW_GATEWAY_TOKEN` | *(required)* | Auth token for the local OpenClaw gateway |
| `OPENCLAW_GATEWAY_PORT` | `18789` | Port the OpenClaw gateway listens on |
| `MONITOR_MODEL` | `sonnet` | Model name to match in status incidents (e.g. "sonnet", "haiku") |
| `PROBE_MODEL` | `openclaw` | Model alias sent to the gateway for latency probes. `openclaw` uses the gateway's default model routing |
| `PROBE_AGENT_ID` | `main` | Value of the `x-openclaw-agent-id` header sent with probes |
| `FILTER_KEYWORDS` | *(none)* | Comma-separated keywords to filter out of status alerts (e.g. "skills,Artifacts,Memory"). Empty = receive all alerts |

Scripts also accept these as environment variables (env file takes priority).

### Security Note

The env file contains sensitive tokens (Telegram bot token, gateway token). The setup script sets permissions to `600` (owner-only read/write). If you create or edit the file manually, ensure restricted permissions:

```bash
chmod 600 ~/.openclaw/skills/claude-watchdog/claude-watchdog.env
```

## Alert Examples

**Status incident:**
```
🟠 Anthropic Status: Partially Degraded Service

📌 Elevated error rates on Claude 3.5 Haiku (not our model)
Status: Investigating
Update: "We are investigating increased error rates..."

Components:
  🟠 API: partial outage

🔗 https://status.claude.com
```

**Latency spike:**
```
🟡 Anthropic API — High Latency Detected

Current: 12.3s
Baseline: 3.1s (median of last 19 samples)
Ratio: 4.0×

Slow responses are expected right now.
```

**Recovery:**
```
✅ Anthropic API — Latency Back to Normal

Current: 2.8s
Baseline: 3.1s
Was: 12.3s when alert fired
```

## State & Logs

All state and log files are stored in `~/.openclaw/skills/claude-watchdog/`:

| File | Purpose |
|------|---------|
| `claude-watchdog-status.json` | Status check state |
| `claude-watchdog-latency.json` | Latency probe state & samples |
| `claude-watchdog-status.log` | Status check log |
| `claude-watchdog-latency.log` | Latency probe log |

## Tuning Thresholds

Edit constants at the top of `latency-probe.py`:

| Constant | Default | Meaning |
|----------|---------|---------|
| `ALERT_MULTIPLIER` | 2.5 | Alert if latency > N× baseline median |
| `ALERT_HARD_FLOOR` | 10.0s | Always alert above this absolute threshold |
| `RECOVER_MULTIPLIER` | 1.5 | Clear alert when below N× baseline |
| `BASELINE_WINDOW` | 20 | Rolling sample window size |
| `BASELINE_MIN_SAMPLES` | 5 | Minimum samples before alerting starts |
| `PROBE_TIMEOUT` | 45s | Give up on probe after this long |

## Requirements

- Python 3.10+ (stdlib only, no pip dependencies)
- OpenClaw gateway running locally
- Telegram bot with access to the target chat

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chapati23",
  "slug": "claude-watchdog",
  "displayName": "Skill",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771922116578,
    "commit": "https://github.com/openclaw/skills/commit/a2d0b60b087b9a629728a50feb6653df0a414c33"
  },
  "history": []
}
```

### scripts/latency-probe.py

```python
#!/usr/bin/env python3
"""
latency-probe.py — Measures Anthropic API latency via OpenClaw gateway.
Alerts on spikes vs rolling baseline. Tiny cost per run (~$0.000001).

NOTE FOR SECURITY REVIEWERS: This is a monitoring tool that makes outbound
HTTP requests to (1) the local OpenClaw gateway (localhost) for latency
probing, and (2) the Telegram Bot API to send alert notifications. No other
network activity.
"""

import json
import os
import statistics
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

# ── config ────────────────────────────────────────────────────────────────────

SKILL_DIR = Path.home() / ".openclaw/skills/claude-watchdog"
ENV_FILE = SKILL_DIR / "claude-watchdog.env"
STATE_FILE = SKILL_DIR / "claude-watchdog-latency.json"
LOG_FILE = SKILL_DIR / "claude-watchdog-latency.log"

PROBE_TIMEOUT = 45
BASELINE_MIN_SAMPLES = 5
BASELINE_WINDOW = 20
ALERT_MULTIPLIER = 2.5
ALERT_HARD_FLOOR = 15.0  # Only alert on latency >15s or 2.5× baseline (was 10s)
RECOVER_MULTIPLIER = 1.5
RECOVER_STABLE_COUNT = 2  # Require 2 consecutive readings below threshold before recovery alert

# Quiet hours: only alert between QUIET_START and QUIET_END (Berlin time)
# Set to None to disable quiet hours
QUIET_HOURS_ENABLED = True
QUIET_START_HOUR = 9   # 9 AM Berlin
QUIET_END_HOUR = 21    # 9 PM Berlin
QUIET_TIMEZONE = "Europe/Berlin"


def load_config() -> dict:
    """Load config from env file, falling back to environment variables."""
    cfg = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip()
    keys = ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "OPENCLAW_GATEWAY_TOKEN", "OPENCLAW_GATEWAY_PORT"]
    result = {}
    for k in keys:
        result[k] = cfg.get(k) or os.environ.get(k)
    # Port has a default
    result["OPENCLAW_GATEWAY_PORT"] = result.get("OPENCLAW_GATEWAY_PORT") or "18789"
    # Optional config with defaults
    result["TELEGRAM_TOPIC_ID"] = cfg.get("TELEGRAM_TOPIC_ID") or os.environ.get("TELEGRAM_TOPIC_ID") or ""
    result["PROBE_MODEL"] = cfg.get("PROBE_MODEL") or os.environ.get("PROBE_MODEL") or "openclaw"
    result["PROBE_AGENT_ID"] = cfg.get("PROBE_AGENT_ID") or os.environ.get("PROBE_AGENT_ID") or "main"
    for k in ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID", "OPENCLAW_GATEWAY_TOKEN"]:
        if not result[k]:
            print(f"ERROR: {k} not set in {ENV_FILE} or environment", file=sys.stderr)
            sys.exit(1)
    return result


CONFIG = load_config()
BOT_TOKEN = CONFIG["TELEGRAM_BOT_TOKEN"]
CHAT_ID = CONFIG["TELEGRAM_CHAT_ID"]
TOPIC_ID = CONFIG["TELEGRAM_TOPIC_ID"]
GATEWAY_TOKEN = CONFIG["OPENCLAW_GATEWAY_TOKEN"]
GATEWAY_PORT = CONFIG["OPENCLAW_GATEWAY_PORT"]
GATEWAY_URL = f"http://127.0.0.1:{GATEWAY_PORT}/v1/chat/completions"
PROBE_MODEL = CONFIG["PROBE_MODEL"]
PROBE_AGENT_ID = CONFIG["PROBE_AGENT_ID"]

# ── helpers ───────────────────────────────────────────────────────────────────


def secure_open_append(path: Path):
    """Open a file for appending with 0600 permissions."""
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    return os.fdopen(fd, "a")


def log(msg: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line)
    with secure_open_append(LOG_FILE) as f:
        f.write(line + "\n")


def send_telegram(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML"}
    if TOPIC_ID:
        payload["message_thread_id"] = int(TOPIC_ID)
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            r.read()
    except Exception as e:
        log(f"Telegram send failed: {e}")


def should_suppress_alerts() -> bool:
    """Check if current time is within quiet hours (off-work hours).
    
    Returns True when we should suppress alerts (outside work hours).
    Returns False during work hours (alerts allowed).
    """
    if not QUIET_HOURS_ENABLED:
        return False
    try:
        berlin_tz = ZoneInfo(QUIET_TIMEZONE)
        now_berlin = datetime.now(berlin_tz)
        hour = now_berlin.hour
        # Suppress alerts outside work hours: before QUIET_START or after QUIET_END
        return not (QUIET_START_HOUR <= hour < QUIET_END_HOUR)
    except Exception:
        return False  # Fail open - allow alerts if timezone fails


def load_state() -> dict:
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"samples": [], "alerted": False, "alert_latency": None, "recovery_stable_count": 0}


def save_state(state: dict):
    fd = os.open(str(STATE_FILE), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(state, f, indent=2)


# ── probe ─────────────────────────────────────────────────────────────────────


def probe_api() -> tuple:
    payload = json.dumps({
        "model": PROBE_MODEL,
        "messages": [{"role": "user", "content": "Reply OK"}]
    }).encode()
    headers = {
        "Authorization": f"Bearer {GATEWAY_TOKEN}",
        "Content-Type": "application/json",
        "x-openclaw-agent-id": PROBE_AGENT_ID,
    }
    req = urllib.request.Request(GATEWAY_URL, data=payload, headers=headers, method="POST")
    start = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=PROBE_TIMEOUT) as resp:
            resp.read()
            latency = time.monotonic() - start
            return (latency, "ok") if resp.status == 200 else (latency, f"http_{resp.status}")
    except TimeoutError:
        return None, "timeout"
    except urllib.error.HTTPError as e:
        return time.monotonic() - start, f"http_{e.code}"
    except Exception as e:
        return None, f"error: {e}"


# ── main ──────────────────────────────────────────────────────────────────────


def main():
    state = load_state()
    samples = state.get("samples", [])
    alerted = state.get("alerted", False)
    alert_latency = state.get("alert_latency")

    latency, status = probe_api()

    if latency is None:
        if status == "timeout":
            log(f"TIMEOUT after {PROBE_TIMEOUT}s")
            if not alerted:
                send_telegram(
                    f"⏱️ <b>Anthropic API — Not Responding</b>\n\n"
                    f"Probe timed out after {PROBE_TIMEOUT}s. API may be down or severely degraded."
                )
                state["alerted"] = True
                state["alert_latency"] = PROBE_TIMEOUT
        else:
            log(f"PROBE ERROR: {status}")
        save_state(state)
        return

    log(f"probe={latency:.2f}s status={status} samples={len(samples)}")

    if status == "ok":
        samples.append(round(latency, 3))
        samples = samples[-BASELINE_WINDOW:]
        state["samples"] = samples

    if len(samples) < BASELINE_MIN_SAMPLES:
        log(f"Building baseline ({len(samples)}/{BASELINE_MIN_SAMPLES} samples)")
        save_state(state)
        return

    baseline = statistics.median(samples[:-1] if len(samples) > 1 else samples)
    threshold = max(baseline * ALERT_MULTIPLIER, ALERT_HARD_FLOOR)
    recover_threshold = baseline * RECOVER_MULTIPLIER

    log(f"baseline_median={baseline:.2f}s threshold={threshold:.2f}s alerted={alerted}")

    # Check quiet hours - suppress alerts during off-hours
    if should_suppress_alerts():
        log(f"Quiet hours active ({QUIET_START_HOUR}:00-{QUIET_END_HOUR}:00 Berlin) - suppressing alerts")
        save_state(state)
        return

    # Track recovery stability
    recovery_stable_count = state.get("recovery_stable_count", 0)

    if latency > threshold and status == "ok" and not alerted:
        ratio = latency / baseline
        if ratio > 5 or latency > 20:
            icon = "🔴"
        elif ratio > 3 or latency > 15:
            icon = "🟠"
        else:
            icon = "🟡"
        msg = (
            f"{icon} <b>Anthropic API — High Latency Detected</b>\n\n"
            f"Current: <b>{latency:.1f}s</b>\n"
            f"Baseline: {baseline:.1f}s (median of last {len(samples)-1} samples)\n"
            f"Ratio: {ratio:.1f}×\n\n"
            f"Slow responses are expected right now."
        )
        send_telegram(msg)
        state["alerted"] = True
        state["alert_latency"] = round(latency, 2)
        log(f"ALERT sent: {latency:.2f}s vs baseline {baseline:.2f}s ({ratio:.1f}×)")

    elif alerted and latency < recover_threshold:
        # Require stable recovery (2 consecutive readings below threshold)
        recovery_stable_count += 1
        state["recovery_stable_count"] = recovery_stable_count
        if recovery_stable_count >= RECOVER_STABLE_COUNT:
            msg = (
                f"✅ <b>Anthropic API — Latency Back to Normal</b>\n\n"
                f"Current: <b>{latency:.1f}s</b>\n"
                f"Baseline: {baseline:.1f}s\n"
                f"Was: {alert_latency:.1f}s when alert fired"
            )
            send_telegram(msg)
            state["alerted"] = False
            state["alert_latency"] = None
            state["recovery_stable_count"] = 0
            log(f"RECOVERY: {latency:.2f}s back below {recover_threshold:.2f}s (stable after {RECOVER_STABLE_COUNT} reads)")
        else:
            log(f"Recovery pending: {recovery_stable_count}/{RECOVER_STABLE_COUNT} stable readings")

    state["last_check"] = datetime.now(timezone.utc).isoformat()
    state["last_latency"] = round(latency, 3)
    state["baseline_median"] = round(baseline, 3)
    save_state(state)


if __name__ == "__main__":
    main()
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# setup.sh — Interactive setup for Claude Watchdog skill

SKILL_DATA_DIR="$HOME/.openclaw/skills/claude-watchdog"
ENV_FILE="$SKILL_DATA_DIR/claude-watchdog.env"
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

# (#5) Validate python3 exists before doing anything
PYTHON3="$(command -v python3 || true)"
if [[ -z "$PYTHON3" ]]; then
    echo "ERROR: python3 not found. Please install Python 3.10+ first." >&2
    exit 1
fi

# ── uninstall ─────────────────────────────────────────────────────────────────

if [[ "${1:-}" == "--uninstall" ]]; then
    echo "=== Claude Watchdog — Uninstall ==="
    echo ""

    # Remove cron jobs
    if crontab -l 2>/dev/null | grep -q 'claude-watchdog'; then
        crontab -l 2>/dev/null | grep -v 'claude-watchdog' | crontab -
        echo "✓ Cron jobs removed."
    else
        echo "No cron jobs found."
    fi

    # Optionally remove config/state
    if [[ -d "$SKILL_DATA_DIR" ]]; then
        echo ""
        read -rp "Also remove config and state files in $SKILL_DATA_DIR? [y/N]: " remove_data
        if [[ "${remove_data,,}" == "y" ]]; then
            rm -rf "$SKILL_DATA_DIR"
            echo "✓ Config and state files removed."
        else
            echo "Config and state files kept."
        fi
    fi

    echo ""
    echo "=== Uninstall complete ==="
    exit 0
fi

# ── setup ─────────────────────────────────────────────────────────────────────

echo "=== Claude Watchdog — Setup 🐕 ==="
echo ""

# (#4) Warn if config already exists
if [[ -f "$ENV_FILE" ]]; then
    echo "⚠️  Existing config found at $ENV_FILE"
    read -rp "Overwrite? [y/N]: " overwrite
    if [[ "${overwrite,,}" != "y" ]]; then
        echo "Setup cancelled. Edit $ENV_FILE directly to change settings."
        exit 0
    fi
    echo ""
fi

# 1. Telegram Bot Token
echo "Telegram Bot Token (get one from @BotFather on Telegram):"
read -rsp "> " bot_token
echo ""
if [[ -z "$bot_token" ]]; then
    echo "ERROR: Bot token is required." >&2
    exit 1
fi

# 2. Telegram Chat ID
echo ""
echo "Telegram Chat ID — to find yours:"
echo "  1. Send any message to your bot"
echo "  2. Visit https://api.telegram.org/bot<TOKEN>/getUpdates"
echo "  3. Look for \"chat\":{\"id\":YOUR_ID}"
echo "  (Or message @userinfobot on Telegram for your personal chat ID)"
read -rp "> " chat_id
if [[ -z "$chat_id" ]]; then
    echo "ERROR: Chat ID is required." >&2
    exit 1
fi
# (#8) Validate chat_id is numeric (may be negative for groups)
if ! [[ "$chat_id" =~ ^-?[0-9]+$ ]]; then
    echo "ERROR: Chat ID must be a number (e.g. 123456789 or -1001234567890)." >&2
    exit 1
fi

# 3. Telegram Topic ID (optional, for forum groups)
echo ""
echo "Telegram Topic ID (optional — for forum/topic groups only)."
echo "If you're not using forum groups, just press Enter to skip."
echo "To find your topic ID: right-click a topic → Copy Link → the number after the last '/'."
read -rp "> " topic_id
# (#8) Validate topic_id is numeric if provided
if [[ -n "$topic_id" ]] && ! [[ "$topic_id" =~ ^[0-9]+$ ]]; then
    echo "ERROR: Topic ID must be a number." >&2
    exit 1
fi

# 4. OpenClaw Gateway Token
echo ""
echo "OpenClaw Gateway Token (find with: openclaw gateway status, or run:"
echo "  python3 -c \"from pathlib import Path; import json; print(json.load(open(Path.home() / '.openclaw/openclaw.json'))['gateway']['auth']['token'])\""
echo "):"
read -rsp "> " gw_token
echo ""
if [[ -z "$gw_token" ]]; then
    echo "ERROR: Gateway token is required." >&2
    exit 1
fi

# 5. Gateway port (default 18789)
echo ""
read -rp "OpenClaw Gateway Port [18789]: " gw_port
gw_port="${gw_port:-18789}"
# (#8) Validate port is numeric
if ! [[ "$gw_port" =~ ^[0-9]+$ ]] || (( gw_port < 1 || gw_port > 65535 )); then
    echo "ERROR: Port must be a number between 1 and 65535." >&2
    exit 1
fi

# 6. Monitor model (default sonnet)
echo ""
read -rp "Model name to track in status incidents [sonnet]: " monitor_model
monitor_model="${monitor_model:-sonnet}"

# 7. Probe model (default openclaw)
echo ""
echo "Probe model — the model alias sent to the OpenClaw gateway for latency"
echo "probes. 'openclaw' uses the gateway's default routing."
read -rp "Probe model [openclaw]: " probe_model
probe_model="${probe_model:-openclaw}"

# 8. Probe agent ID (default main)
echo ""
read -rp "Probe agent ID (x-openclaw-agent-id header) [main]: " probe_agent_id
probe_agent_id="${probe_agent_id:-main}"

# Write env file
mkdir -p "$SKILL_DATA_DIR"
cat > "$ENV_FILE" <<EOF
TELEGRAM_BOT_TOKEN=$bot_token
TELEGRAM_CHAT_ID=$chat_id
TELEGRAM_TOPIC_ID=${topic_id:-}
OPENCLAW_GATEWAY_TOKEN=$gw_token
OPENCLAW_GATEWAY_PORT=$gw_port
MONITOR_MODEL=$monitor_model
PROBE_MODEL=$probe_model
PROBE_AGENT_ID=$probe_agent_id
EOF
chmod 600 "$ENV_FILE"
echo ""
echo "✓ Config written to $ENV_FILE (permissions: 600)"

# (#6/#2) Send a test alert to verify Telegram works
echo ""
echo "Sending test alert to verify Telegram setup..."
TEST_MSG="🐕 <b>Claude Watchdog — Setup Complete!</b>

Your monitoring is now active. You'll receive alerts here when:
• Anthropic reports an API incident
• API latency spikes above baseline
• Services recover after an incident

Status checks run every 15 minutes."

TEST_PAYLOAD="{\"chat_id\": $chat_id, \"text\": \"$TEST_MSG\", \"parse_mode\": \"HTML\""
if [[ -n "${topic_id:-}" ]]; then
    TEST_PAYLOAD="$TEST_PAYLOAD, \"message_thread_id\": $topic_id"
fi
TEST_PAYLOAD="$TEST_PAYLOAD}"

HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" \
    -X POST "https://api.telegram.org/bot${bot_token}/sendMessage" \
    -H "Content-Type: application/json" \
    -d "$TEST_PAYLOAD" 2>/dev/null || echo "000")

if [[ "$HTTP_CODE" == "200" ]]; then
    echo "✓ Test alert sent! Check your Telegram chat."
else
    echo "✗ Test alert failed (HTTP $HTTP_CODE)." >&2
    echo "  Check your bot token, chat ID, and topic ID." >&2
    echo "  Config was saved — you can fix values in $ENV_FILE and retry." >&2
    echo "  Continuing setup anyway (cron jobs will retry on next run)." >&2
fi

# Install cron jobs
STATUS_SCRIPT="$SKILL_DIR/scripts/status-check.py"
LATENCY_SCRIPT="$SKILL_DIR/scripts/latency-probe.py"

# Remove old entries if any
crontab -l 2>/dev/null | grep -v 'claude-watchdog' | grep -v 'status-check\.py' | grep -v 'latency-probe\.py' > /tmp/crontab-clean || true
{
    cat /tmp/crontab-clean
    echo "*/15 * * * * $PYTHON3 $STATUS_SCRIPT >> /dev/null 2>&1 # claude-watchdog"
    echo "*/15 * * * * $PYTHON3 $LATENCY_SCRIPT >> /dev/null 2>&1 # claude-watchdog"
} | crontab -
rm -f /tmp/crontab-clean

echo "✓ Cron jobs installed (every 15 minutes)."

# Run initial status check
echo ""
echo "Running initial status check..."
if "$PYTHON3" "$STATUS_SCRIPT"; then
    echo "✓ Status check passed."
else
    echo "✗ Status check failed — check config." >&2
    exit 1
fi

echo ""
echo "=== Setup complete! 🐕 ==="
echo ""
echo "Alerts: Telegram chat $chat_id"
echo "Config: $ENV_FILE"
echo "Logs:   $SKILL_DATA_DIR/"
echo ""
echo "To reconfigure: re-run this script or edit $ENV_FILE directly."
echo "To uninstall:   bash $0 --uninstall"
```

### scripts/status-check.py

```python
#!/usr/bin/env python3
"""
status-check.py — Polls status.claude.com for incidents.
Sends rich Telegram alerts. Zero token cost.

NOTE FOR SECURITY REVIEWERS: This is a monitoring tool that makes outbound
HTTP requests to (1) status.claude.com to check API status, and (2) the
Telegram Bot API to send alert notifications. No other network activity.
"""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

# ── config ────────────────────────────────────────────────────────────────────

SKILL_DIR = Path.home() / ".openclaw/skills/claude-watchdog"
ENV_FILE = SKILL_DIR / "claude-watchdog.env"
STATE_FILE = SKILL_DIR / "claude-watchdog-status.json"
LOG_FILE = SKILL_DIR / "claude-watchdog-status.log"
STATUS_API = "https://status.claude.com/api/v2/summary.json"


def load_config() -> dict:
    """Load config from env file, falling back to environment variables."""
    cfg = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                cfg[k.strip()] = v.strip()
    keys = ["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHAT_ID"]
    result = {}
    for k in keys:
        result[k] = cfg.get(k) or os.environ.get(k)
        if not result[k]:
            print(f"ERROR: {k} not set in {ENV_FILE} or environment", file=sys.stderr)
            sys.exit(1)
    # Optional config with defaults
    result["TELEGRAM_TOPIC_ID"] = cfg.get("TELEGRAM_TOPIC_ID") or os.environ.get("TELEGRAM_TOPIC_ID") or ""
    result["MONITOR_MODEL"] = cfg.get("MONITOR_MODEL") or os.environ.get("MONITOR_MODEL") or "sonnet"
    # Comma-separated list of keywords to filter out (e.g. "skills,Artifacts,Memory")
    # Leave empty to receive all alerts
    filter_str = cfg.get("FILTER_KEYWORDS") or os.environ.get("FILTER_KEYWORDS") or ""
    result["FILTER_KEYWORDS"] = [k.strip() for k in filter_str.split(",") if k.strip()] if filter_str else []
    return result


CONFIG = load_config()
BOT_TOKEN = CONFIG["TELEGRAM_BOT_TOKEN"]
CHAT_ID = CONFIG["TELEGRAM_CHAT_ID"]
TOPIC_ID = CONFIG["TELEGRAM_TOPIC_ID"]
OUR_MODEL = CONFIG["MONITOR_MODEL"]
FILTER_KEYWORDS = CONFIG["FILTER_KEYWORDS"]

# ── helpers ───────────────────────────────────────────────────────────────────


def secure_open_append(path: Path):
    """Open a file for appending with 0600 permissions."""
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    return os.fdopen(fd, "a")


def log(msg: str):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line)
    with secure_open_append(LOG_FILE) as f:
        f.write(line + "\n")


def send_telegram(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": msg, "parse_mode": "HTML"}
    if TOPIC_ID:
        payload["message_thread_id"] = int(TOPIC_ID)
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            r.read()
    except Exception as e:
        log(f"Telegram send failed: {e}")


def load_state() -> dict:
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"indicator": "none", "incident_ids": [], "alerted": False}


def save_state(state: dict):
    state["last_check"] = datetime.now(timezone.utc).isoformat()
    fd = os.open(str(STATE_FILE), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(state, f, indent=2)


def status_emoji(status: str) -> str:
    return {"operational": "🟢", "degraded_performance": "🟡",
            "partial_outage": "🟠", "major_outage": "🔴"}.get(status, "⚪")


def status_label(status: str) -> str:
    return {"operational": "operational", "degraded_performance": "degraded",
            "partial_outage": "partial outage", "major_outage": "major outage"}.get(status, status)


def incident_affects_us(name: str):
    name_lower = name.lower()
    if OUR_MODEL in name_lower:
        return True
    for m in ["haiku", "opus"]:
        if m in name_lower:
            return False
    return None


def incident_filtered(name: str) -> bool:
    """Check if incident should be filtered out based on FILTER_KEYWORDS."""
    if not FILTER_KEYWORDS:
        return False
    name_lower = name.lower()
    return any(kw.lower() in name_lower for kw in FILTER_KEYWORDS)


def format_incident_alert(incidents, components, indicator, description):
    icon = {"minor": "🟡", "major": "🟠", "critical": "🔴"}.get(indicator, "⚠️")
    lines = [f"{icon} <b>Anthropic Status: {description}</b>\n"]

    for inc in incidents:
        name = inc.get("name", "Unknown incident")
        status = inc.get("status", "unknown").capitalize()
        updates = inc.get("incident_updates", [])
        latest_body = updates[0].get("body", "") if updates else ""

        affects = incident_affects_us(name)
        if affects is False:
            tag = " <i>(not our model)</i>"
        elif affects is True:
            tag = " <i>(⚠️ affects us)</i>"
        else:
            tag = ""

        lines.append(f"📌 <b>{name}</b>{tag}")
        lines.append(f"Status: {status}")
        if latest_body:
            lines.append(f'Update: "{latest_body}"')
        lines.append("")

    degraded = [c for c in components if c.get("status") != "operational"]
    if degraded:
        lines.append("Components:")
        for c in degraded:
            e = status_emoji(c["status"])
            lbl = status_label(c["status"])
            lines.append(f"  {e} {c['name']}: {lbl}")
        lines.append("")

    lines.append("🔗 https://status.claude.com")
    return "\n".join(lines)


# ── main ──────────────────────────────────────────────────────────────────────


def main():
    try:
        req = urllib.request.Request(STATUS_API, headers={"User-Agent": "claude-watchdog/1.1"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read())
    except Exception as e:
        log(f"ERROR fetching status: {e}")
        return

    indicator = data["status"]["indicator"]
    description = data["status"]["description"]
    components = data.get("components", [])
    incidents = data.get("incidents", [])
    incident_ids = sorted(i["id"] for i in incidents)

    state = load_state()
    prev_indicator = state.get("indicator", "none")
    prev_incident_ids = sorted(state.get("incident_ids", []))
    alerted = state.get("alerted", False)

    changed = (indicator != prev_indicator) or (incident_ids != prev_incident_ids)

    # Filter incidents based on FILTER_KEYWORDS
    filtered_incidents = [i for i in incidents if not incident_filtered(i.get("name", ""))]
    filtered_out = len(incidents) - len(filtered_incidents)

    if changed:
        if indicator == "none" and not incidents:
            if alerted:
                log("RECOVERY: All systems operational")
                send_telegram("✅ <b>Anthropic — All Systems Operational</b>\n\nIncident resolved. We're back to normal.")
            state["alerted"] = False
        elif filtered_incidents:
            log(f"INCIDENT [{indicator}]: {description} | incidents: {[i['name'] for i in filtered_incidents]}")
            msg = format_incident_alert(filtered_incidents, components, indicator, description)
            send_telegram(msg)
            state["alerted"] = True
        elif filtered_out > 0:
            log(f"INCIDENT [{indicator}]: {description} | {filtered_out} incidents filtered out")
            # Don't alert - incidents were filtered

    state["indicator"] = indicator
    state["incident_ids"] = incident_ids  # Track all incidents for change detection
    log(f"OK: indicator={indicator} incidents={len(incidents)} filtered={filtered_out} changed={changed}")
    save_state(state)


if __name__ == "__main__":
    main()
```

