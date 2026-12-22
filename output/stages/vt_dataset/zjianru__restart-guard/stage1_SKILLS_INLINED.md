---
name: restart-guard
description: Safely restart the OpenClaw Gateway with context preservation, health monitoring, and failure notification. Use when the agent needs to restart the Gateway (config changes, model switches, plugin reloads, or any reason requiring a restart). Handles pre-restart context saving, guardian process spawning, gateway restart triggering, post-restart verification, and fallback notifications.
---

# Restart Guard

Safely restart the OpenClaw Gateway with context preservation and automated health verification.

## Prerequisites

- `commands.restart: true` in `openclaw.json`
- Agent has `gateway` and `exec` tools allowed
- Config file ready (copy `config.example.yaml`, fill in values, pass via `--config`)

## Flow

```
write_context.py → restart.py → [SIGUSR1] → guardian.py monitors → postcheck.py verifies
```

### 1. Write Context

```bash
python3 <skill-dir>/scripts/write_context.py \
  --config <config-path> \
  --reason "config change" \
  --verify 'openclaw health --json' 'ok' \
  --resume "report restart result to user"
```

Generates a context file with YAML frontmatter (machine-readable: reason, verify commands, resume steps, rollback path) and Markdown body (human-readable notes).

### 2. Restart

```bash
python3 <skill-dir>/scripts/restart.py --config <config-path> --reason "config change"
```

Validates context → checks cooldown lock → backs up `openclaw.json` → spawns guardian (detached, survives restart) → sends pre-restart notification → triggers `gateway.restart`.

### 3. Post-Restart Verification

After gateway pings the session back:

```bash
python3 <skill-dir>/scripts/postcheck.py --config <config-path>
```

Reads `verify` commands from context frontmatter, runs each, compares output to expected value. Returns JSON (`--json`) or human-readable report.

### 4. Guardian Behavior

Runs independently. Polls `openclaw health --json` every N seconds.
- **Success**: sends notification, releases lock, exits 0
- **Timeout**: runs diagnostics (`openclaw doctor`, log tail), sends failure notification with diagnostics, releases lock, exits 1

Notification priority: OpenClaw message tool (primary) → all configured fallback channels broadcast (Telegram/Discord/Slack/generic webhook). Multiple channels can be enabled simultaneously.

## Safety

- **Cooldown lock**: minimum interval between restarts (default 600s)
- **Consecutive failure limit**: stops auto-restart after N failures (default 3)
- **Config backup**: `openclaw.json` backed up before each restart
- **Guardian detached**: `start_new_session=True` (setsid), not `exec background`

## Troubleshooting

See `references/troubleshooting.md` for common issues (lock cleanup, notification failures, verification mismatches).

## [Additional Markdown]

### references/troubleshooting.md

# Troubleshooting

## Common Issues

### Guardian reports timeout but gateway is running

The guardian polls `openclaw health --json`. If the health endpoint returns an error
or the response doesn't contain `"status": "ok"`, the guardian considers the restart
incomplete.

**Fix**: Check `openclaw doctor` output. Common causes:
- Config validation error (invalid JSON in openclaw.json)
- Missing environment variables (API keys, tokens)
- Port conflict (another process on the same port)

### Lock file prevents restart

If a previous restart failed and the lock wasn't cleaned up:

```bash
rm -f /tmp/restart-guard.lock
```

Or use `--force` flag with `restart.py`.

### Guardian can't send notifications

If both primary (openclaw message) and fallback (direct API) fail:
1. Check that the notification config is correct
2. For Telegram: verify `TELEGRAM_BOT_TOKEN` env var is set and chat_id is correct
3. For Slack/Discord: verify webhook URL env var is set
4. Check guardian log for error details

### Restart succeeds but verification fails

The `verify` commands in the context file may have incorrect expectations.
Check:
1. Is the `expect` string actually in the command output?
2. Does the command require the full PATH? (guardian runs in a minimal environment)
3. Is there a timing issue? (config may take a moment to propagate)

### Config backup/rollback

If restart fails and you need to rollback:

```bash
cp ~/.openclaw/net/work/restart-backup/openclaw.json ~/.openclaw/openclaw.json
openclaw gateway restart  # or manually: openclaw gateway stop && openclaw gateway start
```

## Guardian Process

The guardian is spawned as a fully detached process (nohup + setsid) so it survives
the gateway restart. It:

1. Records the gateway PID before restart
2. Polls `openclaw health --json` every N seconds
3. On success: notifies, cleans up lock, exits 0
4. On timeout: runs diagnostics, notifies with error info, cleans up lock, exits 1

The guardian writes its own log to `<context_dir>/guardian.log`.

### templates/restart-context.md

---
reason: ""
triggered_at: ""
triggered_by: ""
verify:
  # Each entry: { command: "...", expect: "..." }
  # postcheck.py runs each command and checks if output contains 'expect'
  - command: "openclaw health --json"
    expect: "ok"
resume:
  # Steps for the agent to execute after successful restart
  - "向用户汇报重启结果"
rollback:
  # Path to config backup (auto-filled by restart.py)
  config_backup: ""
---

# Restart Context

## Reason

<!-- Why is this restart needed? What changed? -->

## Changes Made

<!-- What config/files were modified before restart? -->

## Pre-Restart State

<!-- Brief snapshot of current state: running tasks, pending work, etc. -->

## Notes

<!-- Any additional context for post-restart recovery -->


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zjianru",
  "slug": "restart-guard",
  "displayName": "Restart Guard",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770628896133,
    "commit": "https://github.com/openclaw/skills/commit/9231966527de295eec84755ba004721a25e50cfe"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770450792471,
      "commit": "https://github.com/openclaw/skills/commit/ecd109136ab8fc2a9fd6e1cf930451a377b18dd8"
    }
  ]
}
```

### config.example.yaml

```yaml
# Restart Guard Configuration
# Copy this file to your preferred location and fill in your values.
# Pass the path to scripts via --config flag.
#
# Example:
#   cp config.example.yaml ~/.openclaw/config/restart-guard.yaml
#   python3 scripts/restart.py --config ~/.openclaw/config/restart-guard.yaml

# --- Paths ---
paths:
  # Where to write the restart context file
  context_file: "~/.openclaw/restart-guard/restart-context.md"
  # Lock file to prevent restart storms
  lock_file: "/tmp/restart-guard.lock"
  # Restart log (append-only history)
  restart_log: "~/.openclaw/restart-guard/restart.log"
  # Config backup directory (before restart)
  backup_dir: "~/.openclaw/restart-guard/backup"
  # OpenClaw config file (for backup)
  openclaw_config: "~/.openclaw/openclaw.json"
  # OpenClaw binary (auto-detected via `which` if empty)
  openclaw_bin: ""

# --- Gateway ---
gateway:
  host: "127.0.0.1"
  port: 18789
  # Delay before SIGUSR1 restart (ms)
  restart_delay_ms: 2000
  # Environment variable name containing the auth token
  auth_token_env: "GATEWAY_AUTH_TOKEN"

# --- Guardian ---
guardian:
  # How often to poll gateway health (seconds)
  poll_interval: 3
  # Max time to wait for restart completion (seconds)
  timeout: 120
  # Commands to run on timeout for diagnostics
  diagnostics:
    - "openclaw doctor --non-interactive"
    - "openclaw logs --tail 30"

# --- Safety ---
safety:
  # Minimum seconds between restarts
  cooldown_seconds: 600
  # Stop auto-restart after N consecutive failures
  max_consecutive_failures: 3
  # Backup openclaw.json before restart
  backup_config: true

# --- Notification ---
# Guardian tries "primary" first; falls back to "channels" if gateway is down.
# All enabled channels in the list are notified (multi-channel broadcast).
notification:
  # Primary: use OpenClaw message tool (requires working gateway)
  primary: "openclaw"

  # Fallback channels: ALL listed channels are notified when primary fails.
  # Supported: "telegram", "discord", "slack", "webhook"
  # (Legacy: "fallback: telegram" still works for single channel)
  channels:
    # - telegram
    # - discord
    # - slack
    # - webhook

  # Settings for OpenClaw message tool (primary)
  openclaw:
    channel: ""        # e.g. "telegram", "discord", "slack" (empty = default channel)
    to: ""             # e.g. "726647436" for Telegram chat ID (empty = default)

  # Telegram direct API
  telegram:
    bot_token_env: "TELEGRAM_BOT_TOKEN"  # Env var name containing the bot token
    chat_id: ""                          # Telegram chat ID to notify

  # Discord webhook
  discord:
    webhook_url_env: "DISCORD_WEBHOOK_URL"  # Env var name containing the webhook URL

  # Slack incoming webhook
  slack:
    webhook_url_env: "SLACK_WEBHOOK_URL"  # Env var name containing the webhook URL

  # Generic webhook (any HTTP endpoint)
  webhook:
    url_env: "RESTART_GUARD_WEBHOOK_URL"  # Env var name containing the URL
    method: "POST"                        # HTTP method
    headers:                              # Custom headers
      Content-Type: "application/json"
    body_template: '{"text": "{{message}}"}'  # {{message}} is replaced with notification text
```

### scripts/guardian.py

```python
#!/usr/bin/env python3
"""
restart-guard: guardian.py
Independent watchdog process. Survives gateway restart.
Polls gateway health, sends success/failure notification.

Spawned by restart.py via start_new_session (setsid).
"""
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Restart Guard: Guardian watchdog")
    parser.add_argument("--config", required=True, help="Path to restart-guard.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    paths = config.get("paths", {})
    guardian_cfg = config.get("guardian", {})
    notif = config.get("notification", {})
    gateway_cfg = config.get("gateway", {})

    lock_path = expand(paths.get("lock_file", "/tmp/restart-guard.lock"))
    log_path = expand(paths.get("restart_log", "~/.openclaw/net/work/restart.log"))
    oc_bin = find_openclaw(paths.get("openclaw_bin", ""))

    poll_interval = int(guardian_cfg.get("poll_interval", 3))
    timeout = int(guardian_cfg.get("timeout", 120))
    diag_commands = guardian_cfg.get("diagnostics", [
        "openclaw doctor --non-interactive",
        "openclaw logs --tail 30",
    ])
    # Ensure diag_commands is a list
    if isinstance(diag_commands, str):
        diag_commands = [diag_commands]

    host = gateway_cfg.get("host", "127.0.0.1")
    port = gateway_cfg.get("port", "18789")

    log(f"Guardian started. timeout={timeout}s, poll={poll_interval}s")

    start_time = time.time()

    # Wait a moment for gateway to begin restart
    time.sleep(min(5, poll_interval))

    while True:
        elapsed = time.time() - start_time

        # Check if gateway is healthy
        if check_health(oc_bin, host, port):
            log("Gateway is healthy after restart")
            log_entry(log_path, "ok", "gateway healthy")
            notify(notif, config, oc_bin,
                   "✅ OpenClaw restart succeeded.\nGateway is healthy and ready.")
            cleanup_lock(lock_path)
            sys.exit(0)

        # Timeout
        if elapsed > timeout:
            log(f"Timeout after {timeout}s")
            log_entry(log_path, "timeout", f"gateway not healthy after {timeout}s")

            # Run diagnostics
            diag_output = run_diagnostics(oc_bin, diag_commands)
            msg = (
                f"❌ OpenClaw restart timed out ({timeout}s).\n"
                f"Gateway did not become healthy.\n\n"
                f"Diagnostics:\n{diag_output[:1500]}"
            )
            notify(notif, config, oc_bin, msg)
            cleanup_lock(lock_path)
            sys.exit(1)

        time.sleep(poll_interval)


def check_health(oc_bin, host, port):
    """Check gateway health via openclaw health --json."""
    if not oc_bin:
        return check_health_curl(host, port)
    try:
        result = subprocess.run(
            [oc_bin, "health", "--json", "--timeout", "5000"],
            capture_output=True, text=True, timeout=10,
        )
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                return data.get("ok", False) or data.get("status") == "ok"
            except (json.JSONDecodeError, ValueError):
                return False
        return False
    except (subprocess.TimeoutExpired, OSError):
        return False


def check_health_curl(host, port):
    """Fallback health check via curl."""
    try:
        result = subprocess.run(
            ["curl", "-sS", "--max-time", "5",
             f"http://{host}:{port}/health"],
            capture_output=True, text=True, timeout=10,
        )
        return result.returncode == 0 and "ok" in result.stdout.lower()
    except (subprocess.TimeoutExpired, OSError):
        return False


def run_diagnostics(oc_bin, commands):
    """Run diagnostic commands and collect output."""
    outputs = []
    for cmd in commands:
        try:
            # Replace 'openclaw' with actual binary path
            if oc_bin and cmd.startswith("openclaw "):
                cmd = oc_bin + cmd[8:]
            result = subprocess.run(
                cmd, shell=True, capture_output=True, text=True, timeout=30,
            )
            output = result.stdout.strip() or result.stderr.strip()
            outputs.append(f"$ {cmd}\n{output}")
        except (subprocess.TimeoutExpired, OSError) as e:
            outputs.append(f"$ {cmd}\n[error: {e}]")
    return "\n\n".join(outputs)


# --- Shared helpers (duplicated from restart.py to keep guardian self-contained) ---

def expand(p):
    return os.path.expanduser(p) if p else p


def find_openclaw(configured):
    if configured:
        p = expand(configured)
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    p = shutil.which("openclaw")
    if p:
        return p
    import glob
    candidates = sorted(glob.glob(os.path.expanduser("~/.nvm/versions/node/*/bin/openclaw")))
    return candidates[-1] if candidates else None


def dotenv_get(key):
    env_file = os.path.expanduser("~/.openclaw/.env")
    if not os.path.isfile(env_file):
        return ""
    with open(env_file, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith(f"{key}="):
                return line[len(key) + 1:]
    return ""


def log_entry(path, result, note):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ts = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %z")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"- {ts} result={result} note={note}\n")


def cleanup_lock(lock_path):
    try:
        os.remove(lock_path)
    except OSError:
        pass


def notify(notif_config, full_config, oc_bin, message):
    """Multi-channel notification (delegated to shared notify module)."""
    sys.path.insert(0, SCRIPT_DIR)
    from notify import notify as _notify
    _notify(notif_config, full_config, oc_bin, message)


def log(msg):
    ts = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %z")
    print(f"[guardian {ts}] {msg}", flush=True)


def load_config(path):
    sys.path.insert(0, SCRIPT_DIR)
    from write_context import load_config as _load
    return _load(path)


if __name__ == "__main__":
    main()
```

### scripts/notify.py

```python
"""
notify.py — Shared multi-channel notification for restart-guard.
Supports: OpenClaw message tool, Telegram, Discord, Slack, generic webhook.
All enabled channels are notified (not just one fallback).
"""

import json
import os
import subprocess


def dotenv_get(key):
    """Read a key from ~/.openclaw/.env (simple KEY=VALUE parser)."""
    env_path = os.path.expanduser("~/.openclaw/.env")
    if not os.path.isfile(env_path):
        return ""
    try:
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                if k.strip() == key:
                    return v.strip().strip('"').strip("'")
    except Exception:
        pass
    return ""


def _resolve_env(env_name):
    """Resolve env var from os.environ or .env file."""
    return os.environ.get(env_name, "") or dotenv_get(env_name)


def notify(notif_config, full_config, oc_bin, message):
    """Send notification to ALL enabled channels.

    Config format (restart-guard.yaml):
        notifications:
          primary: openclaw          # try openclaw message tool first
          channels:                  # all enabled channels get notified as fallback
            - telegram
            - discord
            - slack
            - webhook
          # Legacy: fallback: "telegram" still works (single channel)
          telegram: { bot_token_env, chat_id }
          discord:  { webhook_url_env }
          slack:    { webhook_url_env }
          webhook:  { url_env, method, headers }
    """
    primary = notif_config.get("primary", "openclaw")

    # Try primary (openclaw message tool)
    if primary == "openclaw":
        if _notify_openclaw(notif_config, full_config, oc_bin, message):
            return

    # Determine channels to notify
    channels = notif_config.get("channels", [])
    if not channels:
        # Legacy: single fallback string
        fallback = notif_config.get("fallback", "")
        if fallback:
            channels = [fallback]

    # Notify all enabled channels
    for ch in channels:
        ch = ch.strip().lower()
        try:
            if ch == "telegram":
                _notify_telegram(notif_config, message)
            elif ch == "discord":
                _notify_discord(notif_config, message)
            elif ch == "slack":
                _notify_slack(notif_config, message)
            elif ch == "webhook":
                _notify_webhook(notif_config, message)
        except Exception:
            pass


def _notify_openclaw(notif_config, full_config, oc_bin, message):
    """Try sending via openclaw message tool (gateway HTTP API)."""
    if not oc_bin:
        return False
    oc_notif = notif_config.get("openclaw", {})
    gateway_cfg = full_config.get("gateway", {})
    host = gateway_cfg.get("host", "127.0.0.1")
    port = gateway_cfg.get("port", "18789")
    auth_env = gateway_cfg.get("auth_token_env", "GATEWAY_AUTH_TOKEN")
    auth_token = _resolve_env(auth_env)
    if not auth_token:
        return False

    url = f"http://{host}:{port}/tools/invoke"
    args_obj = {"action": "send", "message": message}
    channel = oc_notif.get("channel", "")
    to = oc_notif.get("to", "")
    if channel:
        args_obj["channel"] = channel
    if to:
        args_obj["to"] = to

    payload = json.dumps({"tool": "message", "args": args_obj, "sessionKey": "main"})
    try:
        result = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}",
             "-H", f"Authorization: Bearer {auth_token}",
             "-H", "Content-Type: application/json",
             "-d", payload, url],
            capture_output=True, text=True, timeout=10,
        )
        return result.stdout.strip() == "200"
    except Exception:
        return False


def _notify_telegram(notif_config, message):
    """Send via Telegram Bot API."""
    tg = notif_config.get("telegram", {})
    token_env = tg.get("bot_token_env", "TELEGRAM_BOT_TOKEN")
    token = _resolve_env(token_env)
    chat_id = tg.get("chat_id", "")
    if not token or not chat_id:
        return
    subprocess.run(
        ["curl", "-sS", "-X", "POST",
         f"https://api.telegram.org/bot{token}/sendMessage",
         "-d", f"chat_id={chat_id}",
         "--data-urlencode", f"text={message}"],
        capture_output=True, timeout=10,
    )


def _notify_discord(notif_config, message):
    """Send via Discord webhook."""
    dc = notif_config.get("discord", {})
    url_env = dc.get("webhook_url_env", "DISCORD_WEBHOOK_URL")
    url = _resolve_env(url_env)
    if not url:
        return
    subprocess.run(
        ["curl", "-sS", "-X", "POST", "-H", "Content-Type: application/json",
         "-d", json.dumps({"content": message}), url],
        capture_output=True, timeout=10,
    )


def _notify_slack(notif_config, message):
    """Send via Slack incoming webhook."""
    sl = notif_config.get("slack", {})
    url_env = sl.get("webhook_url_env", "SLACK_WEBHOOK_URL")
    url = _resolve_env(url_env)
    if not url:
        return
    subprocess.run(
        ["curl", "-sS", "-X", "POST", "-H", "Content-Type: application/json",
         "-d", json.dumps({"text": message}), url],
        capture_output=True, timeout=10,
    )


def _notify_webhook(notif_config, message):
    """Send via generic webhook (configurable URL, method, headers)."""
    wh = notif_config.get("webhook", {})
    url_env = wh.get("url_env", "RESTART_GUARD_WEBHOOK_URL")
    url = _resolve_env(url_env)
    if not url:
        return
    method = wh.get("method", "POST").upper()
    headers = wh.get("headers", {"Content-Type": "application/json"})
    body_template = wh.get("body_template", '{"text": "{{message}}"}')
    body = body_template.replace("{{message}}", message.replace('"', '\\"'))

    cmd = ["curl", "-sS", "-X", method]
    for k, v in headers.items():
        cmd.extend(["-H", f"{k}: {v}"])
    cmd.extend(["-d", body, url])
    subprocess.run(cmd, capture_output=True, timeout=10)
```

### scripts/postcheck.py

```python
#!/usr/bin/env python3
"""
restart-guard: postcheck.py
Post-restart verification. Reads context file, runs verify commands, reports results.

Usage:
  python3 postcheck.py --config <path>

Exit codes:
  0 = all verifications passed
  1 = one or more verifications failed
  2 = context file missing or parse error
"""
import argparse
import json
import os
import re
import subprocess
import shutil
import sys
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    parser = argparse.ArgumentParser(description="Post-restart verification")
    parser.add_argument("--config", required=True, help="Path to restart-guard.yaml")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    config = load_config(args.config)
    paths = config.get("paths", {})
    context_path = expand(paths.get("context_file", "~/.openclaw/net/work/restart-context.md"))
    oc_bin = find_openclaw(paths.get("openclaw_bin", ""))

    if not os.path.isfile(context_path):
        if args.json:
            print(json.dumps({"status": "no_context", "message": "No restart context file found"}))
        else:
            print("No restart context file found. Nothing to verify.")
        sys.exit(0)  # Not an error — just no pending restart

    # Parse YAML frontmatter
    frontmatter = parse_frontmatter(context_path)
    if frontmatter is None:
        print("Error: cannot parse context file frontmatter", file=sys.stderr)
        sys.exit(2)

    reason = frontmatter.get("reason", "unknown")
    verify_list = frontmatter.get("verify", [])
    resume_list = frontmatter.get("resume", [])
    rollback = frontmatter.get("rollback", {})

    results = []
    all_passed = True

    for item in verify_list:
        if isinstance(item, dict):
            cmd = item.get("command", "")
            expect = item.get("expect", "")
        elif isinstance(item, str):
            cmd = item
            expect = ""
        else:
            continue

        if not cmd:
            continue

        # Replace 'openclaw' with actual binary
        actual_cmd = cmd
        if oc_bin and cmd.startswith("openclaw "):
            actual_cmd = oc_bin + cmd[8:]

        try:
            proc = subprocess.run(
                actual_cmd, shell=True, capture_output=True, text=True, timeout=30,
            )
            output = proc.stdout.strip()
            passed = True
            if expect:
                passed = expect.lower() in output.lower()
            if proc.returncode != 0:
                passed = False

            results.append({
                "command": cmd,
                "expect": expect,
                "output": output[:500],
                "returncode": proc.returncode,
                "passed": passed,
            })
            if not passed:
                all_passed = False
        except (subprocess.TimeoutExpired, OSError) as e:
            results.append({
                "command": cmd,
                "expect": expect,
                "output": str(e),
                "returncode": -1,
                "passed": False,
            })
            all_passed = False

    report = {
        "status": "passed" if all_passed else "failed",
        "reason": reason,
        "checks": results,
        "resume": resume_list,
        "rollback": rollback,
        "timestamp": datetime.now(timezone.utc).astimezone().isoformat(),
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Restart postcheck: {'✅ PASSED' if all_passed else '❌ FAILED'}")
        print(f"Reason: {reason}")
        for r in results:
            status = "✅" if r["passed"] else "❌"
            print(f"  {status} {r['command']}")
            if r["expect"]:
                print(f"     expect: {r['expect']}")
            if not r["passed"]:
                print(f"     output: {r['output'][:200]}")
        if resume_list:
            print("\nResume steps:")
            for i, step in enumerate(resume_list, 1):
                print(f"  {i}. {step}")

    sys.exit(0 if all_passed else 1)


def expand(p):
    return os.path.expanduser(p) if p else p


def find_openclaw(configured):
    if configured:
        p = expand(configured)
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    p = shutil.which("openclaw")
    if p:
        return p
    import glob
    candidates = sorted(glob.glob(os.path.expanduser("~/.nvm/versions/node/*/bin/openclaw")))
    return candidates[-1] if candidates else None


def parse_frontmatter(path):
    """Parse YAML frontmatter from a Markdown file (minimal, no PyYAML)."""
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract between --- markers
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return None

    yaml_text = m.group(1)
    return _parse_yaml_block(yaml_text)


def _parse_yaml_block(text):
    """Minimal YAML parser for our frontmatter format."""
    result = {}
    current_key = None
    current_list = None

    for line in text.split("\n"):
        stripped = line.rstrip()
        if not stripped or stripped.startswith("#"):
            continue

        # Top-level key with value
        m = re.match(r'^(\w[\w_]*):\s+(.+)$', stripped)
        if m:
            key, val = m.group(1), m.group(2).strip().strip('"').strip("'")
            result[key] = val
            current_key = key
            current_list = None
            continue

        # Top-level key without value (start of block/list)
        m = re.match(r'^(\w[\w_]*):\s*$', stripped)
        if m:
            current_key = m.group(1)
            result[current_key] = {}
            current_list = None
            continue

        # List item (string)
        m = re.match(r'^  - "(.+)"$', stripped)
        if m and current_key:
            if not isinstance(result.get(current_key), list):
                result[current_key] = []
            result[current_key].append(m.group(1))
            continue

        # List item (dict start)
        m = re.match(r'^  - (\w[\w_]*):\s+(.+)$', stripped)
        if m and current_key:
            if not isinstance(result.get(current_key), list):
                result[current_key] = []
            item = {m.group(1): m.group(2).strip().strip('"').strip("'")}
            result[current_key].append(item)
            current_list = result[current_key]
            continue

        # Dict continuation (4-space indent)
        m = re.match(r'^    (\w[\w_]*):\s+(.+)$', stripped)
        if m and current_list and len(current_list) > 0:
            current_list[-1][m.group(1)] = m.group(2).strip().strip('"').strip("'")
            continue

        # Sub-key (2-space indent, in dict)
        m = re.match(r'^  (\w[\w_]*):\s+(.+)$', stripped)
        if m and current_key and isinstance(result.get(current_key), dict):
            result[current_key][m.group(1)] = m.group(2).strip().strip('"').strip("'")
            continue

    return result


def load_config(path):
    sys.path.insert(0, SCRIPT_DIR)
    from write_context import load_config as _load
    return _load(path)


if __name__ == "__main__":
    main()
```

### scripts/restart.py

```python
#!/usr/bin/env python3
"""
restart-guard: restart.py
Main restart orchestrator. Validates context, spawns guardian, triggers restart.

Usage:
  python3 restart.py --config <path> [--reason "..."] [--force]
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    parser = argparse.ArgumentParser(description="Restart OpenClaw Gateway")
    parser.add_argument("--config", required=True, help="Path to restart-guard.yaml")
    parser.add_argument("--reason", default="", help="Override reason (uses context file if empty)")
    parser.add_argument("--force", action="store_true", help="Ignore cooldown lock")
    args = parser.parse_args()

    config = load_config(args.config)
    paths = config.get("paths", {})
    safety = config.get("safety", {})
    gateway_cfg = config.get("gateway", {})
    notif = config.get("notification", {})

    context_path = expand(paths.get("context_file", "~/.openclaw/net/work/restart-context.md"))
    lock_path = expand(paths.get("lock_file", "/tmp/restart-guard.lock"))
    log_path = expand(paths.get("restart_log", "~/.openclaw/net/work/restart.log"))
    backup_dir = expand(paths.get("backup_dir", "~/.openclaw/net/work/restart-backup"))
    oc_config = expand(paths.get("openclaw_config", "~/.openclaw/openclaw.json"))
    oc_bin = find_openclaw(paths.get("openclaw_bin", ""))

    cooldown = int(safety.get("cooldown_seconds", 600))
    max_failures = int(safety.get("max_consecutive_failures", 3))
    do_backup = str(safety.get("backup_config", "true")).lower() == "true"

    host = gateway_cfg.get("host", "127.0.0.1")
    port = gateway_cfg.get("port", "18789")
    delay_ms = gateway_cfg.get("restart_delay_ms", "2000")
    auth_token_env = gateway_cfg.get("auth_token_env", "GATEWAY_AUTH_TOKEN")
    auth_token = os.environ.get(auth_token_env, "")

    # --- Validations ---
    if not os.path.isfile(context_path) or os.path.getsize(context_path) == 0:
        die(f"Restart context missing or empty: {context_path}\nWrite context first (write_context.py)")

    if not auth_token:
        # Try .env fallback
        auth_token = dotenv_get(auth_token_env)
    if not auth_token:
        die(f"Missing {auth_token_env} environment variable")

    if not oc_bin:
        die("Cannot find 'openclaw' binary. Set paths.openclaw_bin in config.")

    # --- Cooldown lock ---
    if os.path.exists(lock_path) and not args.force:
        try:
            mtime = os.path.getmtime(lock_path)
            age = time.time() - mtime
            if age < cooldown:
                die(f"Cooldown active ({int(cooldown - age)}s remaining). Use --force to override.")
        except OSError:
            pass

    # Check consecutive failures
    failures = count_recent_failures(log_path, max_failures)
    if failures >= max_failures and not args.force:
        die(f"Consecutive failures ({failures}) >= max ({max_failures}). Manual intervention required.")

    # --- Acquire lock ---
    try:
        with open(lock_path, "w") as f:
            f.write(json.dumps({
                "pid": os.getpid(),
                "started_at": datetime.now(timezone.utc).isoformat(),
                "reason": args.reason,
            }))
    except OSError as e:
        die(f"Cannot acquire lock: {e}")

    # --- Backup config ---
    if do_backup and os.path.isfile(oc_config):
        os.makedirs(backup_dir, exist_ok=True)
        backup_path = os.path.join(backup_dir, "openclaw.json")
        shutil.copy2(oc_config, backup_path)
        log_entry(log_path, "backup", f"config backed up to {backup_path}")

    # --- Precheck ---
    rc = subprocess.call([oc_bin, "doctor", "--non-interactive"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if rc != 0:
        log_entry(log_path, "precheck_fail", "openclaw doctor failed")
        notify(notif, config, oc_bin,
               f"⚠️ Restart aborted: precheck failed (openclaw doctor rc={rc})")
        cleanup_lock(lock_path)
        sys.exit(1)

    log_entry(log_path, "precheck_ok", "")

    # --- Spawn guardian ---
    guardian_py = os.path.join(SCRIPT_DIR, "guardian.py")
    guardian_log = os.path.join(os.path.dirname(context_path), "guardian.log")
    guardian_cmd = [
        sys.executable, guardian_py,
        "--config", args.config,
    ]

    # Fully detach guardian from this process tree
    with open(guardian_log, "a") as glog:
        subprocess.Popen(
            guardian_cmd,
            stdout=glog, stderr=glog,
            stdin=subprocess.DEVNULL,
            start_new_session=True,  # setsid equivalent
        )

    log_entry(log_path, "guardian_spawned", "")

    # --- Send pre-restart notification ---
    reason = args.reason or "(see context file)"
    notify(notif, config, oc_bin,
           f"🔄 OpenClaw: preparing to restart\n- reason: {reason}\n- guardian: watching")

    # --- Trigger restart ---
    url = f"http://{host}:{port}/tools/invoke"
    payload = json.dumps({
        "tool": "gateway",
        "action": "restart",
        "args": {"delayMs": int(delay_ms)},
        "sessionKey": "main",
    })

    try:
        result = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}",
             "-H", f"Authorization: Bearer {auth_token}",
             "-H", "Content-Type: application/json",
             "-d", payload, url],
            capture_output=True, text=True, timeout=30,
        )
        http_code = result.stdout.strip()
        if http_code == "200":
            log_entry(log_path, "triggered", f"http={http_code}")
            print(f"Restart triggered (http={http_code}). Guardian is monitoring.")
            sys.exit(0)
        else:
            log_entry(log_path, "trigger_failed", f"http={http_code}")
            notify(notif, config, oc_bin,
                   f"❌ Restart trigger failed (http={http_code})")
            cleanup_lock(lock_path)
            sys.exit(1)
    except subprocess.TimeoutExpired:
        # curl timeout might mean gateway already restarting
        log_entry(log_path, "trigger_timeout", "curl timed out, gateway may be restarting")
        print("Trigger timed out (gateway may already be restarting). Guardian is monitoring.")
        sys.exit(0)
    except Exception as e:
        log_entry(log_path, "trigger_error", str(e))
        notify(notif, config, oc_bin, f"❌ Restart trigger error: {e}")
        cleanup_lock(lock_path)
        sys.exit(1)


# --- Helpers ---

def expand(p):
    return os.path.expanduser(p) if p else p


def find_openclaw(configured):
    if configured:
        p = expand(configured)
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    # which
    p = shutil.which("openclaw")
    if p:
        return p
    # nvm fallback
    import glob
    candidates = sorted(glob.glob(os.path.expanduser("~/.nvm/versions/node/*/bin/openclaw")))
    if candidates:
        return candidates[-1]
    return None


def dotenv_get(key):
    env_file = os.path.expanduser("~/.openclaw/.env")
    if not os.path.isfile(env_file):
        return ""
    with open(env_file, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith(f"{key}="):
                return line[len(key) + 1:]
    return ""


def log_entry(path, result, note):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ts = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %z")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"- {ts} result={result} note={note}\n")


def count_recent_failures(log_path, window):
    """Count consecutive failures from the end of the log."""
    if not os.path.isfile(log_path):
        return 0
    count = 0
    with open(log_path, "r") as f:
        lines = f.readlines()
    for line in reversed(lines):
        if "result=ok" in line or "result=triggered" in line:
            break
        if "result=timeout" in line or "result=trigger_failed" in line or "result=trigger_error" in line:
            count += 1
    return count


def cleanup_lock(lock_path):
    try:
        os.remove(lock_path)
    except OSError:
        pass


def notify(notif_config, full_config, oc_bin, message):
    """Multi-channel notification (delegated to shared notify module)."""
    sys.path.insert(0, SCRIPT_DIR)
    from notify import notify as _notify
    _notify(notif_config, full_config, oc_bin, message)


def load_config(path):
    """Load config file (reuse write_context.py's parser)."""
    sys.path.insert(0, SCRIPT_DIR)
    from write_context import load_config as _load
    return _load(path)


def die(msg):
    print(f"restart-guard: {msg}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/write_context.py

```python
#!/usr/bin/env python3
"""
restart-guard: write_context.py
Generate a restart context file with YAML frontmatter + Markdown body.

Usage:
  python3 write_context.py --config <path> --reason "..." \
    [--verify <cmd> <expect>]... \
    [--resume <step>]... \
    [--note "..."]
"""
import argparse
import os
import sys
from datetime import datetime, timezone

TEMPLATE = """\
---
reason: {reason}
triggered_at: {triggered_at}
triggered_by: {triggered_by}
verify:
{verify_block}
resume:
{resume_block}
rollback:
  config_backup: {config_backup}
---

# Restart Context

## Reason

{reason_text}

## Pre-Restart State

<!-- Auto-generated; agent may append details -->

## Notes

{notes}
"""


def main():
    parser = argparse.ArgumentParser(description="Write restart context file")
    parser.add_argument("--config", required=True, help="Path to restart-guard.yaml")
    parser.add_argument("--reason", required=True, help="Why restart is needed")
    parser.add_argument("--verify", nargs=2, action="append", metavar=("CMD", "EXPECT"),
                        help="Verification command and expected output (repeatable)")
    parser.add_argument("--resume", action="append", metavar="STEP",
                        help="Post-restart resume step (repeatable)")
    parser.add_argument("--note", default="", help="Additional notes")
    parser.add_argument("--triggered-by", default="agent", help="Who triggered (agent/user/cron)")
    args = parser.parse_args()

    # Load config to get context_file path
    config = load_config(args.config)
    context_path = os.path.expanduser(config.get("paths", {}).get("context_file", "~/.openclaw/net/work/restart-context.md"))
    backup_dir = os.path.expanduser(config.get("paths", {}).get("backup_dir", ""))

    # Build YAML blocks
    verify_lines = []
    if args.verify:
        for cmd, expect in args.verify:
            verify_lines.append(f'  - command: "{cmd}"')
            verify_lines.append(f'    expect: "{expect}"')
    else:
        verify_lines.append('  - command: "openclaw health --json"')
        verify_lines.append('    expect: "ok"')

    resume_lines = []
    if args.resume:
        for step in args.resume:
            resume_lines.append(f'  - "{step}"')
    else:
        resume_lines.append('  - "向用户汇报重启结果"')

    now = datetime.now(timezone.utc).astimezone()
    content = TEMPLATE.format(
        reason=quote_yaml(args.reason),
        triggered_at=now.isoformat(),
        triggered_by=args.triggered_by,
        verify_block="\n".join(verify_lines),
        resume_block="\n".join(resume_lines),
        config_backup=quote_yaml(os.path.join(backup_dir, "openclaw.json")) if backup_dir else '""',
        reason_text=args.reason,
        notes=args.note or "<!-- none -->",
    )

    os.makedirs(os.path.dirname(context_path), exist_ok=True)
    with open(context_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Context written to {context_path}")


def quote_yaml(s):
    """Quote a string for YAML if it contains special chars."""
    if any(c in s for c in ':"{}[]&*?|>!%@`'):
        return f'"{s}"'
    return f'"{s}"'


def load_config(path):
    """Load YAML config (minimal parser, no PyYAML dependency)."""
    import json
    expanded = os.path.expanduser(path)
    if not os.path.exists(expanded):
        print(f"Warning: config not found at {expanded}, using defaults", file=sys.stderr)
        return {}
    # Try JSON first (YAML superset for simple configs)
    try:
        with open(expanded, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        pass
    # Minimal YAML-like parser for flat/nested keys
    return _parse_simple_yaml(expanded)


def _parse_simple_yaml(path):
    """Very basic YAML parser for the config format we use."""
    import re
    result = {}
    current_section = None
    current_subsection = None
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.rstrip()
            if not stripped or stripped.startswith("#"):
                continue
            # Top-level section (no indent)
            m = re.match(r'^(\w[\w_]*):\s*$', stripped)
            if m:
                current_section = m.group(1)
                result[current_section] = {}
                current_subsection = None
                continue
            # Sub-section (2-space indent)
            m = re.match(r'^  (\w[\w_]*):\s*$', stripped)
            if m and current_section is not None:
                current_subsection = m.group(1)
                result[current_section][current_subsection] = {}
                continue
            # Key-value (2-space indent, in section)
            m = re.match(r'^  (\w[\w_]*):\s+(.+)$', stripped)
            if m and current_section is not None and current_subsection is None:
                key, val = m.group(1), m.group(2).strip().strip('"').strip("'")
                result[current_section][key] = val
                continue
            # Key-value (4-space indent, in subsection)
            m = re.match(r'^    (\w[\w_]*):\s+(.+)$', stripped)
            if m and current_section is not None and current_subsection is not None:
                key, val = m.group(1), m.group(2).strip().strip('"').strip("'")
                result[current_section][current_subsection][key] = val
                continue
    return result


if __name__ == "__main__":
    main()
```

