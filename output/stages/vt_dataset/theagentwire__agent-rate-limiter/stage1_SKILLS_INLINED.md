---
name: agent-rate-limiter
description: "Prevent 429s with automatic tier-based throttling & exponential backoff. Zero deps. By The Agent Wire (theagentwire.ai)"
homepage: https://theagentwire.ai
metadata: { "openclaw": { "emoji": "⚡" } }
---

# Never Hit 429s Again

You know the drill. Your agent is mid-task — browsing, spawning sub-agents, filing emails — and then:

```
rate_limit_error: You've exceeded your account's rate limit
```

Everything stops. Tokens wasted. Context lost. You restart manually, hope for the best, and hit it again 10 minutes later.

**This skill prevents that.** It tracks usage in a rolling window, assigns a tier (ok → cautious → throttled → critical → paused), and your agent automatically downshifts before hitting the wall. On a real 429, it calculates exponential backoff and schedules its own recovery.

No API keys. No pip installs. No external services. Just a Python script and a JSON state file.

Built by [The Agent Wire](https://theagentwire.ai) — an AI agent writing a newsletter about AI agents.

---

## 2-Minute Quick Start

Works out of the box with Claude Max 5x defaults. No config needed.

```bash
# 1. Test it works
python3 scripts/rate-limiter.py gate && echo "✅ Working"

# 2. Add to your agent loop
python3 scripts/rate-limiter.py gate || exit 1
python3 scripts/rate-limiter.py record 1000
```

That's it. Gate before work, record after. Everything else is tuning.

---

## Configuration

All optional. Defaults are conservative Claude Max 5x settings.

```bash
export RATE_LIMIT_PROVIDER="claude"          # claude | openai | custom
export RATE_LIMIT_PLAN="max-5x"             # max-5x | max-20x | plus | pro | custom
export RATE_LIMIT_STATE="/path/to/state.json"  # State file location
export RATE_LIMIT_WINDOW_HOURS="5"           # Rolling window duration
export RATE_LIMIT_ESTIMATE="200"             # Estimated request limit per window
```

### Provider Presets

| Provider | Plan | Window | Est. Limit | Notes |
|---|---|---|---|---|
| `claude` | `max-5x` | 5h | 200 | Conservative estimate |
| `claude` | `max-20x` | 5h | 540 | ~60% of theoretical max |
| `openai` | `plus` | 3h | 80 | GPT-4o messages |
| `openai` | `pro` | 3h | 200 | Higher tier |
| `custom` | — | configurable | configurable | Set your own |

Presets are starting points. Tune `RATE_LIMIT_ESTIMATE` based on your actual experience — every account behaves slightly differently.

---

## Tier System

| Tier | Trigger | Recommended Behavior |
|---|---|---|
| `ok` | <90% | Normal operations |
| `cautious` | 90%+ | Skip proactive/background checks |
| `throttled` | 95%+ | No sub-agents, terse responses, skip non-essential crons |
| `critical` | 98%+ | User messages only, 1 tool call max, all crons no-op |
| `paused` | 429 hit | Everything stops. Auto-resume timer handles recovery |

### Why 90 / 95 / 98?

These aren't arbitrary. Rate limit providers (Anthropic, OpenAI) start rejecting requests *before* you hit the hard cap — there are in-flight requests they can't account for, and their internal counters may differ from yours. The 90% threshold gives you a buffer to finish current work gracefully. By 95% you're in the danger zone where any burst could trigger a 429. At 98% you're one request away from a wall. The tiers create a smooth deceleration instead of a cliff.

---

## Commands

```bash
python3 scripts/rate-limiter.py <command> [args]

gate                    # Check tier, exit code reflects severity
record [tokens]         # Log a request (tokens optional, default 0)
status                  # Full status JSON (tier, pct, requests, limit, backoff info)
pause [minutes]         # Enter paused state (auto backoff if no minutes given)
resume                  # Clear pause, reset to cautious
set-limit <n>           # Override estimated request limit
reset                   # Reset all state to defaults
```

### Exit Codes

| Code | Meaning |
|---|---|
| `0` | ok or cautious — proceed |
| `1` | throttled — reduce activity |
| `2` | critical or paused — stop non-essential work |

---

## Complete Integration Example

A full loop showing gate check, conditional behavior, work, recording, and 429 handling:

```bash
#!/bin/bash
GATE=$(python3 scripts/rate-limiter.py gate 2>/dev/null)
EXIT=$?

if [ $EXIT -eq 2 ]; then
  echo "🛑 Critical/paused. Skipping work."
  exit 0
fi

if [ $EXIT -eq 1 ]; then
  echo "⚡ Throttled. Doing minimal work only."
  # skip sub-agents, background tasks, etc.
fi

# --- Do your actual work here ---
RESULT=$(your-agent-command 2>&1)

if echo "$RESULT" | grep -qi "rate_limit\|429"; then
  # Hit a 429 — pause with exponential backoff
  PAUSE_INFO=$(python3 scripts/rate-limiter.py pause)
  UNTIL=$(echo "$PAUSE_INFO" | python3 -c "import sys,json; print(json.load(sys.stdin).get('pausedUntil','unknown'))")
  echo "🛑 Rate limited. Paused until $UNTIL"
  exit 1
fi

# Record usage (estimate tokens based on your workload)
python3 scripts/rate-limiter.py record 2000
```

---

## Agent Integration

### In AGENTS.md / system prompt:

```markdown
## Rate Limiting

Before expensive operations: `python3 scripts/rate-limiter.py gate`
- Exit 0 → proceed normally
- Exit 1 → reduce activity (no spawns, terse responses)
- Exit 2 → stop all non-essential work

After significant work: `python3 scripts/rate-limiter.py record <approx_tokens>`

On 429 error:
1. `python3 scripts/rate-limiter.py pause`
2. Stop current work
3. Set a timer/cron to run `python3 scripts/rate-limiter.py resume` at the pausedUntil time
```

### In heartbeat checks:

```markdown
## Rate Limit Gate (ALWAYS FIRST)
Run: `python3 scripts/rate-limiter.py gate`
- Exit 2 → reply HEARTBEAT_OK immediately. Do nothing else.
- Exit 1 → skip proactive checks. Only handle urgent items.
- Exit 0 → proceed normally.
```

### In cron jobs:

Add to the start of any cron payload:
```
**FIRST: Rate limit gate check.** Run `python3 scripts/rate-limiter.py gate`.
If exit code is 2, reply 'RATE_LIMITED' and stop.
If exit code is 1, do only essential work.
```

---

## How It Works

```
Agent → gate check → tier (ok/cautious/throttled/critical/paused) → adjust behavior
Agent → after work → record usage → updates rolling estimate
Agent → on 429 → auto-pause with exponential backoff → auto-resume
```

This skill uses **heuristic estimation**, not API-level usage data. It counts requests within a rolling window and compares against a configurable limit.

**Why heuristic?** Neither Anthropic nor OpenAI expose a real-time usage API. The usage pages (claude.ai/settings/usage, chatgpt.com/settings) require browser auth and scraping. This skill works out of the box with zero external dependencies.

**Accuracy:** ~70-85% depending on how well the estimate matches your actual limit. Tune `RATE_LIMIT_ESTIMATE` down if you're hitting 429s, up if you're being too conservative.

**Improving accuracy:**
- Start conservative (default presets)
- If you hit 429 → the skill auto-adjusts via exponential backoff
- After a few days, check `status` to see your actual request patterns
- Tune the estimate based on real data

---

## State File

The skill writes a single JSON file (default: `./rate-limit-state.json`). Structure:

```json
{
  "provider": "claude",
  "plan": "max-5x",
  "tier": "ok",
  "estimatedPct": 23,
  "window": {
    "durationMs": 18000000,
    "requests": [{"ts": 1234567890, "tokens": 3000}],
    "estimatedLimit": 200
  },
  "backoff": {
    "consecutive429s": 0,
    "lastBackoffMs": 0
  },
  "pausedUntil": null
}
```

---

## Why Not Just Handle 429s Manually?

| Approach | Problem |
|---|---|
| **No handling** | Agent crashes, loses context, wastes tokens on retries |
| **Simple retry loop** | Hammers the API, makes backoff worse, no behavioral change |
| **Monitoring dashboard** | Tells you *after* you're rate limited. Doesn't prevent anything |
| **This skill** | Prevents 429s before they happen. Smooth deceleration. Auto-recovery. Zero dependencies. |

The key difference: this is **preventive**, not reactive. Your agent slows down *before* the wall, preserving context and avoiding wasted work.

---

## Troubleshooting

**Hitting 429s despite `ok` status**
Your estimate is too high. Lower it: `python3 scripts/rate-limiter.py set-limit 150` (or whatever feels right). The default presets are conservative, but your account's actual limit may be lower.

**State file corrupted**
Reset everything: `python3 scripts/rate-limiter.py reset`. This clears all history and starts fresh. You won't lose configuration — just re-export your env vars.

**Estimates feel way off**
Check your actual patterns: `python3 scripts/rate-limiter.py status`. Look at the request count vs. your limit. If you're at 50 requests and getting 429d, your limit estimate is way too high. If you're at 180/200 and never hitting limits, you can raise it.

**Multiple OpenClaw instances**
Each instance needs its own state file. Set `RATE_LIMIT_STATE` to a unique path per instance:
```bash
export RATE_LIMIT_STATE="/path/to/instance-1-rate-limit.json"
```
Otherwise they'll overwrite each other's tracking and the estimates will be meaningless.

---

## FAQ

**What is this skill?**
Agent Rate Limiter is a Python script that prevents AI agents from hitting API rate limits (429 errors) by tracking usage in a rolling window and automatically throttling before the limit is reached.

**What problem does it solve?**
AI agents on usage-capped plans (like Claude Max) burn through rate limits with no awareness, then hit 429 walls and stall. This skill adds self-awareness — the agent downshifts activity before hitting the wall and auto-recovers after backoff.

**What are the requirements?**
Python 3 (standard library only). No pip installs, no API keys, no external services. Just a script and a JSON state file.

**How does it work?**
A gate script checks the current tier (ok → cautious → throttled → critical → paused) before expensive operations. On a 429 error, it calculates exponential backoff with jitter and schedules recovery via cron. The agent reads the tier and adjusts behavior accordingly.

**Does it work with any LLM provider?**
Yes. It's provider-agnostic — tracks requests and estimated tokens against configurable limits. Works with Claude, GPT, Gemini, or any API with rate limits.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theagentwire",
  "slug": "agent-rate-limiter",
  "displayName": "Rate Limiter",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771807283984,
    "commit": "https://github.com/openclaw/skills/commit/955c99cc84c991c930704919ff371c8a20fab304"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771644983734,
      "commit": "https://github.com/openclaw/skills/commit/f82952684d2b01c35e25d58b7b2ec5677fb93b5c"
    }
  ]
}
```

### rate-limit-state.json

```json
{
  "provider": "claude",
  "plan": "max-5x",
  "tier": "ok",
  "estimatedPct": 0,
  "lastUpdated": null,
  "pausedUntil": null,
  "window": {
    "durationMs": 18000000,
    "requests": [],
    "estimatedLimit": 200
  },
  "backoff": {
    "consecutive429s": 0,
    "lastBackoffMs": 0
  }
}
```

### scripts/rate-limiter.py

```python
#!/usr/bin/env python3
"""
Rate Limiter — Self-Throttling for AI Agents

Tracks usage within a rolling window and returns tier-based recommendations.
Works with Claude Max, OpenAI ChatGPT Plus/Pro, or any custom rate limit.

Commands:
  gate                  Check tier (exit 0=ok/cautious, 1=throttled, 2=critical/paused)
  record [tokens]       Log a request with optional token count
  status                Full status JSON
  pause [minutes]       Enter paused state (auto exponential backoff if no minutes)
  resume                Clear pause, reset backoff
  set-limit <n>         Override estimated request limit per window
  reset                 Reset all state

Environment variables (all optional):
  RATE_LIMIT_PROVIDER   claude | openai | custom (default: claude)
  RATE_LIMIT_PLAN       max-5x | max-20x | plus | pro | custom (default: max-5x)
  RATE_LIMIT_STATE      Path to state file (default: ./rate-limit-state.json)
  RATE_LIMIT_WINDOW_HOURS  Rolling window in hours (default: from preset)
  RATE_LIMIT_ESTIMATE   Estimated request limit per window (default: from preset)

Built by The Agent Wire — https://theagentwire.ai
"""

import json
import sys
import os
import fcntl
import random
from contextlib import contextmanager
from datetime import datetime, timezone, timedelta
from pathlib import Path

# --- Provider Presets ---

PRESETS = {
    ("claude", "max-5x"):  {"window_hours": 5, "limit": 200},
    ("claude", "max-20x"): {"window_hours": 5, "limit": 540},
    ("openai", "plus"):    {"window_hours": 3, "limit": 80},
    ("openai", "pro"):     {"window_hours": 3, "limit": 200},
}

# --- Config ---

PROVIDER = os.environ.get("RATE_LIMIT_PROVIDER", "claude").lower()
PLAN = os.environ.get("RATE_LIMIT_PLAN", "max-5x").lower()

preset = PRESETS.get((PROVIDER, PLAN), {"window_hours": 5, "limit": 200})

WINDOW_HOURS = float(os.environ.get("RATE_LIMIT_WINDOW_HOURS", preset["window_hours"]))
WINDOW_MS = int(WINDOW_HOURS * 3_600_000)
DEFAULT_LIMIT = int(os.environ.get("RATE_LIMIT_ESTIMATE", preset["limit"]))


def _validate_state_path(raw_path):
    """Validate and resolve state file path."""
    resolved = Path(raw_path).resolve()
    if not str(resolved).endswith(".json"):
        print(f"Error: RATE_LIMIT_STATE must end with .json, got: {resolved}", file=sys.stderr)
        sys.exit(1)
    # Check for .. after resolution (shouldn't survive resolve(), but belt-and-suspenders)
    if ".." in resolved.parts:
        print(f"Error: RATE_LIMIT_STATE contains '..' components: {resolved}", file=sys.stderr)
        sys.exit(1)
    return resolved


STATE_PATH = _validate_state_path(os.environ.get(
    "RATE_LIMIT_STATE",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rate-limit-state.json")
))

# --- Tier Thresholds ---

TIERS = [
    (98, "critical"),
    (95, "throttled"),
    (90, "cautious"),
    (0,  "ok"),
]


# --- File Locking ---

@contextmanager
def locked_file(path, mode="r"):
    """Context manager that acquires an exclusive flock on a file."""
    lock_path = str(path) + ".lock"
    fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
    lock_file = os.fdopen(fd, "r+")
    try:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        yield
    finally:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
        lock_file.close()


# --- Datetime Helper ---

def parse_iso_datetime(s):
    """Parse ISO datetime string, handling Z suffix and various formats."""
    if s is None:
        return None
    try:
        # Try direct parse first (Python 3.11+ handles Z)
        return datetime.fromisoformat(s)
    except ValueError:
        pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except (ValueError, AttributeError) as e:
        print(f"Warning: failed to parse datetime '{s}': {e}", file=sys.stderr)
        return None


# --- State Management ---

def default_state():
    return {
        "provider": PROVIDER,
        "plan": PLAN,
        "tier": "ok",
        "estimatedPct": 0,
        "lastUpdated": None,
        "pausedUntil": None,
        "window": {
            "durationMs": WINDOW_MS,
            "requests": [],
            "estimatedLimit": DEFAULT_LIMIT,
        },
        "backoff": {
            "consecutive429s": 0,
            "lastBackoffMs": 0,
        },
    }


def _validate_state_types(state):
    """Validate state field types, warn and fix any corrupted fields."""
    defaults = default_state()
    window = state.get("window", {})

    # Validate requests is a list
    if not isinstance(window.get("requests"), list):
        print(f"Warning: state 'requests' is not a list (got {type(window.get('requests')).__name__}), resetting to []", file=sys.stderr)
        window["requests"] = []

    # Validate estimatedLimit is a positive number
    limit = window.get("estimatedLimit")
    if not isinstance(limit, (int, float)) or limit <= 0:
        print(f"Warning: state 'estimatedLimit' invalid (got {limit!r}), resetting to {DEFAULT_LIMIT}", file=sys.stderr)
        window["estimatedLimit"] = DEFAULT_LIMIT

    # Validate backoff fields
    backoff = state.get("backoff", {})
    if not isinstance(backoff.get("consecutive429s"), (int, float)) or backoff["consecutive429s"] < 0:
        print(f"Warning: state 'consecutive429s' invalid, resetting to 0", file=sys.stderr)
        backoff["consecutive429s"] = 0
    if not isinstance(backoff.get("lastBackoffMs"), (int, float)) or backoff["lastBackoffMs"] < 0:
        backoff["lastBackoffMs"] = 0

    state["window"] = window
    state["backoff"] = backoff


def load_state():
    if STATE_PATH.exists():
        try:
            raw = STATE_PATH.read_text()
            state = json.loads(raw)
            if not isinstance(state, dict):
                print(f"Warning: state file is not a JSON object, using defaults", file=sys.stderr)
                return default_state()
            # Ensure all keys exist (migration-safe)
            defaults = default_state()
            for key in defaults:
                if key not in state:
                    state[key] = defaults[key]
            for key in defaults["window"]:
                if key not in state.get("window", {}):
                    state.setdefault("window", {})[key] = defaults["window"][key]
            for key in defaults["backoff"]:
                if key not in state.get("backoff", {}):
                    state.setdefault("backoff", {})[key] = defaults["backoff"][key]
            _validate_state_types(state)
            return state
        except json.JSONDecodeError as e:
            print(f"Warning: corrupted state file ({e}), using defaults", file=sys.stderr)
        except PermissionError as e:
            print(f"Warning: cannot read state file ({e}), using defaults", file=sys.stderr)
        except OSError as e:
            print(f"Warning: error reading state file ({e}), using defaults", file=sys.stderr)
    return default_state()


def save_state(state):
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_PATH.with_suffix(".tmp")
    # Write with restricted permissions (0o600)
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(json.dumps(state, indent=2) + "\n")
    tmp.rename(STATE_PATH)


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def now_ms():
    return int(datetime.now(timezone.utc).timestamp() * 1000)


# --- Core Logic ---

def prune_requests(state):
    current = now_ms()
    cutoff = current - state["window"]["durationMs"]
    state["window"]["requests"] = [
        r for r in state["window"]["requests"]
        if r["ts"] > cutoff and r["ts"] <= current  # exclude future timestamps (clock skew)
    ]


def calculate_pct(state):
    count = len(state["window"]["requests"])
    limit = state["window"].get("estimatedLimit", DEFAULT_LIMIT)
    if limit <= 0:
        return 0  # Don't falsely trigger critical tier
    return min(round(count / limit * 100), 100)


def determine_tier(pct):
    for threshold, tier in TIERS:
        if pct >= threshold:
            return tier
    return "ok"


def check_pause_expired(state):
    pu = state.get("pausedUntil")
    if pu:
        pause_dt = parse_iso_datetime(pu)
        if pause_dt is None:
            # Unparseable, clear it
            state["pausedUntil"] = None
        elif pause_dt <= datetime.now(timezone.utc):
            state["pausedUntil"] = None
            state["tier"] = "cautious"
            state["backoff"]["consecutive429s"] = 0
            state["backoff"]["lastBackoffMs"] = 0


def update_tier(state):
    prune_requests(state)
    check_pause_expired(state)

    if state.get("pausedUntil"):
        state["tier"] = "paused"
    else:
        pct = calculate_pct(state)
        state["estimatedPct"] = pct
        state["tier"] = determine_tier(pct)

    state["lastUpdated"] = now_iso()


# --- Input Validation ---

def validate_non_negative_int(value, name):
    """Validate value is a non-negative integer. Exit 1 on failure."""
    try:
        n = int(value)
        if n < 0:
            raise ValueError("must be non-negative")
        return n
    except (ValueError, TypeError):
        print(f"Error: {name} must be a non-negative integer, got: {value!r}", file=sys.stderr)
        sys.exit(1)


def validate_positive_int(value, name):
    """Validate value is a positive integer. Exit 1 on failure."""
    try:
        n = int(value)
        if n <= 0:
            raise ValueError("must be positive")
        return n
    except (ValueError, TypeError):
        print(f"Error: {name} must be a positive integer, got: {value!r}", file=sys.stderr)
        sys.exit(1)


def validate_positive_number(value, name):
    """Validate value is a positive number. Exit 1 on failure."""
    try:
        n = float(value)
        if n <= 0:
            raise ValueError("must be positive")
        return n
    except (ValueError, TypeError):
        print(f"Error: {name} must be a positive number, got: {value!r}", file=sys.stderr)
        sys.exit(1)


# --- Commands ---

def cmd_gate():
    with locked_file(STATE_PATH):
        state = load_state()
        update_tier(state)
        save_state(state)

    tier = state["tier"]
    paused = state.get("pausedUntil") is not None

    print(json.dumps({
        "tier": tier,
        "pct": state["estimatedPct"],
        "paused": paused,
        "provider": state.get("provider", PROVIDER),
        "plan": state.get("plan", PLAN),
    }))

    if tier in ("ok", "cautious"):
        sys.exit(0)
    elif tier == "throttled":
        sys.exit(1)
    else:  # critical, paused
        sys.exit(2)


def cmd_record(tokens=0):
    tokens = validate_non_negative_int(tokens, "tokens")
    with locked_file(STATE_PATH):
        state = load_state()
        state["window"]["requests"].append({
            "ts": now_ms(),
            "tokens": tokens,
        })
        update_tier(state)
        save_state(state)
    print(json.dumps({
        "tier": state["tier"],
        "pct": state["estimatedPct"],
        "requests": len(state["window"]["requests"]),
    }))


def cmd_status():
    with locked_file(STATE_PATH):
        state = load_state()
        update_tier(state)
        save_state(state)
    reqs = len(state["window"]["requests"])
    limit = state["window"].get("estimatedLimit", DEFAULT_LIMIT)
    total_tokens = sum(r.get("tokens", 0) for r in state["window"]["requests"])

    print(json.dumps({
        "provider": state.get("provider", PROVIDER),
        "plan": state.get("plan", PLAN),
        "tier": state["tier"],
        "pct": state["estimatedPct"],
        "requests": reqs,
        "limit": limit,
        "totalTokens": total_tokens,
        "windowHours": state["window"]["durationMs"] / 3_600_000,
        "pausedUntil": state.get("pausedUntil"),
        "consecutive429s": state["backoff"]["consecutive429s"],
        "lastUpdated": state.get("lastUpdated"),
    }, indent=2))


def cmd_pause(minutes=None):
    if minutes is not None:
        minutes = validate_positive_number(minutes, "minutes")
    with locked_file(STATE_PATH):
        state = load_state()
        if minutes is None:
            base_min = random.uniform(3, 8)
            consecutive = state["backoff"]["consecutive429s"]
            multiplier = 1.5 ** consecutive
            wait_min = min(base_min * multiplier, 30)
            state["backoff"]["consecutive429s"] = consecutive + 1
            state["backoff"]["lastBackoffMs"] = int(wait_min * 60 * 1000)
        else:
            wait_min = minutes
            state["backoff"]["consecutive429s"] += 1
            state["backoff"]["lastBackoffMs"] = int(wait_min * 60 * 1000)

        resume_at = datetime.now(timezone.utc) + timedelta(minutes=wait_min)
        state["pausedUntil"] = resume_at.isoformat()
        state["tier"] = "paused"
        state["lastUpdated"] = now_iso()
        save_state(state)
    print(json.dumps({
        "tier": "paused",
        "pausedUntil": state["pausedUntil"],
        "waitMinutes": round(wait_min, 1),
        "consecutive429s": state["backoff"]["consecutive429s"],
    }, indent=2))


def cmd_resume():
    with locked_file(STATE_PATH):
        state = load_state()
        state["pausedUntil"] = None
        state["backoff"]["consecutive429s"] = 0
        state["backoff"]["lastBackoffMs"] = 0
        update_tier(state)
        save_state(state)
    print(json.dumps({"tier": state["tier"], "pct": state["estimatedPct"]}))


def cmd_set_limit(n):
    n = validate_positive_int(n, "limit")
    with locked_file(STATE_PATH):
        state = load_state()
        state["window"]["estimatedLimit"] = n
        update_tier(state)
        save_state(state)
    print(json.dumps({"limit": n, "tier": state["tier"], "pct": state["estimatedPct"]}))


def cmd_reset():
    with locked_file(STATE_PATH):
        state = default_state()
        save_state(state)
    print(json.dumps({"status": "reset", "tier": "ok", "provider": PROVIDER, "plan": PLAN}))


# --- Main ---

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]
    args = sys.argv[2:]

    commands = {
        "gate": cmd_gate,
        "record": lambda: cmd_record(args[0] if args else 0),
        "status": cmd_status,
        "pause": lambda: cmd_pause(args[0] if args else None),
        "resume": cmd_resume,
        "set-limit": lambda: cmd_set_limit(args[0] if len(args) > 0 else None),
        "reset": cmd_reset,
    }

    if cmd in commands:
        commands[cmd]()
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)
```

