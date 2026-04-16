---
name: tbot-controller
version: 1.0.0
author: PlusGenie
tags: [openclaw, tbot, tradingboat, trading, docker, ibkr]
description: Operate TradingBoat/TBOT (TBOT runtime stack) via a controlled automation interface (DB-first queries; lifecycle control on explicit request).
metadata: {"openclaw":{"emoji":"🛥️","requires":{"bins":["uv"]},"install":[{"id":"uv-brew","kind":"brew","formula":"uv","bins":["uv"],"label":"Install uv (brew)"}]}}
---

## What this skill does
- Query TBOT sqlite DB for alerts/orders/errors/portfolio (DB-first)
- Start/stop TradingBoat/TBOT (docker compose or systemd)
- Fetch health/status (containers, ports, basic checks) only when explicitly requested
- Read recent logs only when explicitly requested

## Safety rules
- Default to **read-only** operations (status/logs) unless user explicitly requests a control action.
- For any state-changing action (start/stop/restart/send), require explicit confirmation via the flag **--run-it** or environment variable **RUN_IT=1**. The controller will refuse execution otherwise.
- Never print secrets (webhook keys, tokens). Redact them.

## Refusal criteria (must-stop conditions)
The agent MUST stop and ask for user action if any of the following is true:
- Runtime location is unknown and discovery cannot uniquely resolve it.
- The TBOT database path cannot be found or opened read-only.
- A request would start/stop/restart services or send signals **without** `--run-it` / `RUN_IT=1`.
- A request implies destructive DB changes (DROP/TRUNCATE/ALTER) or “run arbitrary SQL”.

## Prerequisites (first-time users)
This skill controls a **separate** TBOT runtime stack. The reference/runtime implementation is:

- **openclaw-on-tradingboat (TBOT runtime stack)**: https://github.com/PlusGenie/openclaw-on-tradingboat

This `tbot-controller` skill **does not** download or install the runtime for you. If the runtime is missing, the skill will run **read-only** DB helpers where possible, but status/logs/control actions will fail until the runtime exists.

### Install the runtime (recommended)
1) Clone the runtime repo:

```bash
git clone https://github.com/PlusGenie/openclaw-on-tradingboat.git
cd openclaw-on-tradingboat
```

2) Ensure you can start it manually (outside this skill). For Docker Compose based installs, this typically means:

```bash
docker compose up -d
```

3) Tell this skill where the runtime lives (recommended):

- Set `TBOT_COMPOSE_DIR` to the folder that contains `docker-compose.yml` or `compose.yaml`.

Examples:

```bash
export TBOT_COMPOSE_DIR="$HOME/develop/github/openclaw-on-tradingboat"
```

Or add it to `~/.openclaw/.env` / your skill `env` block in `openclaw.json`.

### Configure runtime secrets (outside this skill)
- TBOT typically uses a `.env` file for broker credentials and webhook keys.
- **Do not** commit secrets to git.
- If you are unsure whether the runtime is set to **paper** or **live**, this skill must **refuse** to execute any trade/action until you confirm which it is.

## Install / script permissions
This skill is invoked via a bash entrypoint script. Ensure it is executable:

```bash
chmod +x scripts/tbot.sh
```

### Python deps (OpenClaw-native)
This skill uses **uv** to run Python scripts in an isolated environment and auto-install dependencies from:
- `{baseDir}/scripts/requirements.txt`

Install uv (macOS):
```bash
brew install uv
```

ClawHub packaging note: if you publish this skill, ensure `scripts/` (including `requirements.txt`) is included at the **root** of the repo.

## IMPORTANT: DB-first, discovery only for status/control

DB queries do **NOT** require discovery.
Discovery is required **only** before status/logs/control actions.

OpenClaw must **NOT** hardcode old paths like `~/ib-gateway-docker`.

Always prefer discovery output (usually pointing to `openclaw-on-tradingboat`).

## Commands

### Entry point (required)
OpenClaw MUST invoke this skill via:

```bash
bash scripts/tbot.sh <mode> <args...>
```

Valid modes:
- `ctl` — operations control (docker/systemd)
- `json` — JSON signal generation (schema-validated) and send to TBOT webhook (non-interactive)
- `status` — read-only inspection (probe & discovery)

OpenClaw must never call `python tbot*.py` directly.

### Probe & Discovery (read-only, only for status/control)
When the user says “open TBOT”, “start TBOT”, “TBOT status”, etc., OpenClaw should:

1) **Try discovery first (read-only)**:
```bash
bash scripts/tbot.sh status discover
```

This step is mandatory because the compose folder may change over time
(for example migrating from `ib-gateway-docker` to `openclaw-on-tradingboat`).

2) If discovery returns a resolved runtime, run `ctl` commands by **injecting env vars**:

- Docker example:
```bash
MODE=docker COMPOSE_DIR="<compose_dir>" bash scripts/tbot.sh ctl status
```

Example expected compose folder:

```text
~/develop/github/openclaw-on-tradingboat> 
```

- systemd example:
```bash
MODE=systemd SERVICE_NAME="<service_name>" SYSTEMD_USER="<0|1>" bash scripts/tbot.sh ctl status
```

3) Only if discovery cannot resolve a single runtime, ask **one precise question**:
- Docker Compose: “What is the folder containing docker-compose.yml/compose.yaml? (Usually this is the tbot-runtime (example) folder.)”
- systemd: “What is the service name (and is it --user)?”

Notes:
- Discovery must remain **read-only** (no starting/stopping).
- Use discovery output as the authoritative suggestion for MODE/COMPOSE_DIR/SERVICE_NAME.

### Why this matters
If OpenClaw skips discovery, it may incorrectly report TBOT as DOWN
because it is checking an obsolete compose folder.

### Status (read-only, only if requested)

```bash
bash scripts/tbot.sh ctl status
bash scripts/tbot.sh ctl logs --tail 200
```

Note: With tbot-runtime (example), docker compose typically brings up three containers: ib-gateway-on-tradingboat (gnzsnz/ib-gateway), redis-on-tradingboat, and tbot-on-tradingboat.

Internally:
- Docker: `docker compose ps`, `docker compose logs --tail=200`
- systemd: `systemctl --user status <service>`, `journalctl --user -u <service> -n 200`

### Control (explicit confirmation required)

```bash
bash scripts/tbot.sh ctl start --run-it
bash scripts/tbot.sh ctl stop --run-it
bash scripts/tbot.sh ctl restart --run-it
```

Tip: Use MODE=docker + COMPOSE_DIR pointed at tbot-runtime (example) to control the stack via docker compose.

Internally:
- Docker: `docker compose up -d`, `docker compose down`
- systemd: `systemctl --user start <service>`, `systemctl --user stop <service>`

### JSON signal generation (generate + send)

`json` mode is **non-interactive by design**.
OpenClaw MUST NOT ask the user for webhook details or trading intent if they can be inferred.

Inference rules:
- Webhook URL default: `http://127.0.0.1:5001/webhook` (override with `TBOT_WEBHOOK_URL`)
- Webhook key is read from the TBOT runtime `.env` by default (override with `WEBHOOK_KEY`)
- `orderRef` is auto-generated when omitted
- Natural language like `close 50 NFLX` implies `strategy.close`, `contract=stock`, `qty=50`

`json` mode generates a schema-valid TradingView-style payload and **sends it** to TBOT via webhook.

Defaults / inference rules (do not ask the user):
- **Webhook URL**: default `http://127.0.0.1:5001/webhook` (override with `TBOT_WEBHOOK_URL`).
- **Webhook key**: read from runtime `.env` (override with `WEBHOOK_KEY`).
- **orderRef**: if not provided, auto-generate `Close_<TICKER>_<QTY>_<epoch_ms>`.
- **Close intent**: inferred automatically; do not prompt the user.

```bash
# Example (user: “close 50 NFLX now”)
TBOT_WEBHOOK_URL="http://127.0.0.1:5001/webhook" \
WEBHOOK_KEY="WebhookReceived:123456" \
bash scripts/tbot.sh json \
  --ticker NFLX \
  --direction strategy.close \
  --contract stock \
  --metric qty=50
```

Guarantees:
- Output is validated against `alert_webhook_schema.json`
- Unsupported directions or metrics fail fast
- No network calls or broker actions are performed
- This generator is independent of the gateway container image (e.g., gnzsnz/ib-gateway).

#### Copy-paste JSON output (expected schema shape)
When asked to “generate a TradingView webhook JSON”, OpenClaw should output JSON **exactly like this shape**:

```json
{
  "timestamp": 1710000000000,
  "ticker": "ES1!",
  "currency": "USD",
  "timeframe": "5",
  "clientId": 1,
  "key": "WebhookReceived:123456",
  "contract": "future",
  "orderRef": "Long#1",
  "direction": "strategy.entrylong",
  "exchange": "CME",
  "lastTradeDateOrContractMonth": "202603",
  "multiplier": "50",
  "metrics": [
    {"name": "entry.limit", "value": 0},
    {"name": "entry.stop", "value": 0},
    {"name": "exit.limit", "value": 0},
    {"name": "exit.stop", "value": 0},
    {"name": "qty", "value": 1},
    {"name": "price", "value": 5032.25}
  ]
}
```

Tip (local-first / zero-config examples): it’s OK to use a placeholder `key` value in docs.
For real TradingView → TBOT delivery, set it to your actual shared secret (TVWB key).

### DB inspection (read-only, primary)
- Preferred (via this skill, DB-first):
  - `bash scripts/tbot.sh status db --table orders --format summary --limit 100`
  - `bash scripts/tbot.sh status db --table alerts --format summary --limit 100`
  - `bash scripts/tbot.sh status db --table errors --format summary --limit 100`
  - `bash scripts/tbot.sh status db --table tbot --format summary --limit 100`
  - Use `--format json` to return raw JSON.
- Portfolio/positions are derived from `TBOTORDERS` (same as `/orders/data` in UI).

### Read-only helpers (DB-first)
- Portfolio snapshot:
  - `bash scripts/tbot.sh status portfolio --format summary`
- Errors tail (with grouping):
  - `bash scripts/tbot.sh status errors --format summary --limit 200`
  - `bash scripts/tbot.sh status errors --group --limit 200`
- Health checks (HTTP):
  - `bash scripts/tbot.sh status health --base-url http://127.0.0.1:5001`

Example output (`--format summary`, orders):

```
Totals:
- Market value: 284,103.16
- Unrealized PnL: 134,585.15
- Realized PnL: 0.00

TBOT_TIME        | ORD_TIME                | TICKER | TV_Close | ACTION | TYPE | QTY | LIMIT | STOP | ORDERID | ORDERREF  | STATUS    | POS | MRKVAL     | AVGF     | UnrealPnL  | RealPnL
----------------+-------------------------+--------+----------+--------+------+-----+-------+------+---------+-----------+-----------+-----+------------+----------+------------+--------
2026-02-05 20:06 | 2026-02-05 20:06:12.345 | TSLA   | 399.4796 | BUY    | LMT  | 455 | 0     | 0    | 12345   | Ptf_TSLA  | Portfolio | 455 | 181,763.22 | 187.9038 | 96,266.98  | 0
```

- DB path resolution (first match wins):
  - `--db-path /path/to/tbot_sqlite3`
  - `TBOT_DB_PATH=/path/to/tbot_sqlite3`
  - `TBOT_DB_OFFICE=/path/to/tbot_sqlite3`
- DB location notes:
  - Inside the container, TBOT may create the DB at `/home/tbot/tbot_sqlite3` if no volume is set.
  - Recommended: bind-mount `./runtime/database` to `/home/tbot/database` and set `TBOT_DB_OFFICE=/home/tbot/database/tbot_sqlite3`.
  - With the bind-mount, the host path is:
    - `tbot-runtime (example)/runtime/database/tbot_sqlite3`
- After updating `tbot-runtime (example)/docker-compose.yml`, restart TBOT:
  - `MODE=docker COMPOSE_DIR="/path/to/your/tbot-runtime" bash scripts/tbot.sh ctl restart --run-it`
- Container note:
  - The `tbot` container may not include `sqlite3` CLI; read the DB on the host (preferred) via bind-mount.
- Fallback (manual):
  - `sqlite3 <path> "SELECT ..."`

### Known gaps & intended fixes (tracked)
- Discovery can miss running docker compose stacks; use DB-first commands for portfolio instead of discovery.
- Add explicit subcommands (planned): `errors --tail` (limit), `health` (HTTP checks for `/orders/data` + `/tbot/data`).
- Add a single-line summary mode (planned): totals + top 3 positions + biggest losing position.

## Data signal: TradingView-style webhook JSON generator

### Required fields
This skill generates JSON with fields used by TBOT/TradingBoat style alerts:
- `timestamp` (ms since epoch)
- `ticker` (e.g., `AAPL`, `ES1!`)
- `currency` (e.g., `USD`)
- `timeframe` (e.g., `1`, `5`, `1D`)
- `clientId` (integer; IBKR client ID)
- `key` (TVWB shared key)
- `contract` (e.g., `stock`, `forex`, `crypto`, `future`)
- `orderRef` (string identifier)
- `direction` (e.g., `strategy.entrylong`, `strategy.entryshort`, `strategy.exitlong`, `strategy.exitshort`, `strategy.close`, `strategy.close_all`)
- `exchange`, `lastTradeDateOrContractMonth`, `multiplier` (mostly for futures)
- `metrics` (array of `{name, value}`)

### Example payload
(Uses a placeholder `key` value for copy-paste. Replace with your real TVWB shared key in production.)
```json
{
  "timestamp": 1710000000000,
  "ticker": "ES1!",
  "currency": "USD",
  "timeframe": "5",
  "clientId": 1,
  "key": "WebhookReceived:123456",
  "contract": "future",
  "orderRef": "Long#1",
  "direction": "strategy.entrylong",
  "exchange": "CME",
  "lastTradeDateOrContractMonth": "202603",
  "multiplier": "50",
  "metrics": [
    {"name": "entry.limit", "value": 0},
    {"name": "entry.stop", "value": 0},
    {"name": "exit.limit", "value": 0},
    {"name": "exit.stop", "value": 0},
    {"name": "qty", "value": 1},
    {"name": "price", "value": 5032.25}
  ]
}
```

## [Additional Markdown]

### README.md

# openclaw-skill-tbot-controller

OpenClaw skill to control TradingBoat/TBOT runtimes in a safe, auditable way. This repo provides a thin command router plus utilities for:

- Runtime discovery (docker compose or systemd)
- Read-only status/logs
- Explicit start/stop/restart (only with confirmation)
- TradingView-style webhook JSON generation (schema-validated)

This skill is designed to operate the TradingBoat stack hosted in `openclaw-on-tradingboat`.

## Relationship to openclaw-on-tradingboat

`openclaw-on-tradingboat` is a reference implementation of the TBOT runtime stack (Docker Compose, IB Gateway, Redis, TBOT, etc.).

- Reference runtime repo: https://github.com/PlusGenie/openclaw-on-tradingboat

This repo (`tbot-controller`) does **not** run TradingBoat itself; it provides the OpenClaw control interface that points at an already-running TBOT runtime stack.

Example compose directory (user-specific):

```
<path-to-your>/openclaw-on-tradingboat
```

## Requirements

- `bash`
- `python3`
- Python package `jsonschema` (required for JSON generation)

Install `jsonschema` (example):

```bash
pip3 install jsonschema
```

## Entry Point (required)

OpenClaw must call only this entrypoint:

```bash
bash scripts/tbot.sh <mode> <args...>
```

Modes:

- `status` — read-only discovery and probing
- `ctl` — operations (status/logs/start/stop/restart)
- `json` — webhook JSON generator

## Discovery First (mandatory)

Always discover the runtime before any status/logs/control action. This prevents pointing at an old compose folder.

```bash
bash scripts/tbot.sh status discover
```

If discovery returns a runtime, inject the returned env vars:

Docker example:

```bash
MODE=docker COMPOSE_DIR="<compose_dir>" bash scripts/tbot.sh ctl status
```

Systemd example:

```bash
MODE=systemd SERVICE_NAME="<service_name>" SYSTEMD_USER="<0|1>" bash scripts/tbot.sh ctl status
```

## Read-Only Operations

```bash
bash scripts/tbot.sh ctl status
bash scripts/tbot.sh ctl logs --tail 200
```

## Control Operations (explicit confirmation required)

State-changing actions require `--run-it` (or `RUN_IT=1`).

```bash
bash scripts/tbot.sh ctl start --run-it
bash scripts/tbot.sh ctl stop --run-it
bash scripts/tbot.sh ctl restart --run-it
```

## Webhook JSON Generator

Builds a schema-valid TradingView-style payload (no network calls).

```bash
bash scripts/tbot.sh json \
  --ticker IBM \
  --direction strategy.entrylong \
  --orderRef r1 \
  --contract stock \
  --metric qty=500 \
  --key "WebhookReceived:123456" \
  -o payload.json
```

Defaults (can be overridden with env vars):

- `DEFAULT_CURRENCY` (default `USD`)
- `DEFAULT_TIMEFRAME` (default `1D`)
- `DEFAULT_CLIENT_ID` (default `1`)
- `WEBHOOK_KEY` (required if `--key` is not passed)

Schema source:

```
scripts/schema/alert_webhook_schema.json
```

## DB Inspection (read-only)

This repo does not modify TBOT databases.

Preferred via this skill:

```bash
bash scripts/tbot.sh status db --table orders --format summary --limit 100
bash scripts/tbot.sh status db --table alerts --format summary --limit 100
bash scripts/tbot.sh status db --table errors --format summary --limit 100
bash scripts/tbot.sh status db --table tbot --format summary --limit 100
```

Use `--format json` to return raw JSON.

Read-only helpers (DB-first):

```bash
bash scripts/tbot.sh status portfolio --format summary
bash scripts/tbot.sh status errors --format summary --limit 200
bash scripts/tbot.sh status errors --group --limit 200
bash scripts/tbot.sh status health --base-url http://127.0.0.1:5001
```

Example output (`--format summary`, orders):

```
Totals:
- Market value: 284,103.16
- Unrealized PnL: 134,585.15
- Realized PnL: 0.00

TBOT_TIME        | ORD_TIME                | TICKER | TV_Close | ACTION | TYPE | QTY | LIMIT | STOP | ORDERID | ORDERREF  | STATUS    | POS | MRKVAL     | AVGF     | UnrealPnL  | RealPnL
----------------+-------------------------+--------+----------+--------+------+-----+-------+------+---------+-----------+-----------+-----+------------+----------+------------+--------
2026-02-05 20:06 | 2026-02-05 20:06:12.345 | TSLA   | 399.4796 | BUY    | LMT  | 455 | 0     | 0    | 12345   | Ptf_TSLA  | Portfolio | 455 | 181,763.22 | 187.9038 | 96,266.98  | 0
```

DB path resolution (first match wins):
- `--db-path /path/to/tbot_sqlite3`
- `TBOT_DB_PATH=/path/to/tbot_sqlite3`
- `TBOT_DB_OFFICE=/path/to/tbot_sqlite3`
- If you bind-mount TBOT's DB directory as recommended, the host path is:
  - `openclaw-on-tradingboat/runtime/tbot/tbot_sqlite3`
- After updating `openclaw-on-tradingboat/docker-compose.yml`, restart TBOT:
  - `MODE=docker COMPOSE_DIR="<compose_dir>" bash scripts/tbot.sh ctl restart --run-it`

Fallback (manual):

```bash
sqlite3 <path-to-db> "SELECT ..."
```

## Notes

- Do not call `python tbot*.py` directly; always go through `scripts/tbot.sh`.
- With `openclaw-on-tradingboat`, docker compose typically runs these containers:
- `ib-gateway-on-tradingboat`
- `redis-on-tradingboat`
- `tbot-on-tradingboat`

## Related

- `openclaw-on-tradingboat` (runtime stack)

### references/ops.md

# TBOT Controller references

This folder is optional. It exists to give humans (and agents) a place to look up details without cluttering `SKILL.md`.

## Reference runtime implementation

This skill controls an **external TBOT runtime stack**. One reference implementation (Docker Compose-based) is:

- https://github.com/PlusGenie/openclaw-on-tradingboat

This link is provided as a **reference implementation**, not a hard requirement. Any compatible runtime stack that satisfies the expectations below is acceptable.

## Runtime expectations (summary)

- A TBOT runtime stack must already be running *or* startable by the user (e.g., Docker Compose or systemd).
- This skill **does not** install TBOT, start Docker, or create/migrate databases automatically.
- The preferred “source of truth” is the TBOT SQLite database (read-only by default).

## Safety expectations

- Any state-changing operation requires `--run-it` (or `RUN_IT=1`).
- If paper vs live is unclear, the agent must refuse to execute control or trading actions until the user confirms.

## Database note

The SQLite DB location varies by deployment. This skill supports:
- explicit `--db-path`
- `TBOT_DB_PATH`
- `TBOT_DB_OFFICE`

Bind-mounting the DB to the host is recommended so that DB inspection does not require shell access inside containers.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "plusgenie",
  "slug": "tbot-controller",
  "displayName": "TBOT Controller",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770840745444,
    "commit": "https://github.com/openclaw/skills/commit/e8b06967c1abe162396cb39275a947a2dddab6c7"
  },
  "history": []
}
```

### scripts/requirements.txt

```text
jsonschema>=4.0.0
```

### scripts/schema/__init__.py

```python
```

### scripts/schema/alert_webhook_schema.json

```json
{
    "$schema": "http://json-schema.org/draft-06/schema#",
    "$ref": "#/definitions/Welcome3",
    "definitions": {
        "Welcome3": {
            "type": "object",
            "additionalProperties": false,
            "properties": {
                "timestamp": {
                    "type": "integer"
                },
                "ticker": {
                    "type": "string"
                },
                "timeframe": {
                    "type": "string"
                },
                "clientId": {
                    "type": [
                        "integer",
                        "null"
                    ]
                },
                "currency": {
                    "type": "string"
                },
                "key": {
                    "type": "string"
                },
                "orderRef": {
                    "type": "string"
                },
                "contract": {
                    "type": "string"
                },
                "direction": {
                    "type": "string"
                },
                "metrics": {
                    "type": "array",
                    "items": {
                        "$ref": "#/definitions/Metric"
                    }
                }
            },
            "required": [
                "direction",
                "key",
                "metrics",
                "orderRef",
                "contract",
                "ticker",
                "timeframe",
                "currency",
                "timestamp"
            ],
            "title": "Welcome3"
        },
        "Metric": {
            "type": "object",
            "additionalProperties": false,
            "properties": {
                "name": {
                    "type": "string"
                },
                "value": {
                    "type": "number"
                }
            },
            "required": [
                "name",
                "value"
            ],
            "title": "Metric"
        }
    }
}
```

### scripts/tbot.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# OpenClaw entrypoint (thin router)
# Contract: OpenClaw calls ONLY this script.
# It dispatches into Python modules that each own one responsibility.
#
#   tbot.sh ctl    ...  -> scripts/tbotctl.py
#   tbot.sh json   ...  -> scripts/tbotjson.py
#   tbot.sh status ...  -> scripts/tbotstatus.py (future)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REQ_FILE="$SCRIPT_DIR/requirements.txt"

# Prefer uv (OpenClaw-native). It creates an isolated env and installs deps on demand.
if command -v uv >/dev/null 2>&1; then
  PYTHON_EXEC=(uv run --no-project --with-requirements "$REQ_FILE" python3)
elif command -v python3 >/dev/null 2>&1; then
  echo "Missing dependency: uv" >&2
  echo "Install uv (recommended): https://docs.astral.sh/uv/ (macOS: brew install uv)" >&2
  echo "(This skill expects uv for dependency isolation; python3 alone is not enough.)" >&2
  exit 2
else
  echo "Missing dependencies: uv (preferred) and python3" >&2
  echo "Install uv (recommended): https://docs.astral.sh/uv/ (macOS: brew install uv)" >&2
  exit 2
fi

cmd="${1:-}"
shift || true

case "$cmd" in
  ctl)
    exec "${PYTHON_EXEC[@]}" "$SCRIPT_DIR/tbotctl.py" "$@"
    ;;
  json)
    exec "${PYTHON_EXEC[@]}" "$SCRIPT_DIR/tbotjson.py" "$@"
    ;;
  status)
    if [[ -f "$SCRIPT_DIR/tbotstatus.py" ]]; then
      exec "${PYTHON_EXEC[@]}" "$SCRIPT_DIR/tbotstatus.py" "$@"
    fi
    echo "tbotstatus.py not implemented yet" >&2
    exit 2
    ;;
  -h|--help|"")
    cat <<'EOF'
tbot.sh — OpenClaw entrypoint (thin router)

Usage:
  scripts/tbot.sh ctl    <subcommand> [args...]
  scripts/tbot.sh json   [tbotjson args...]
  scripts/tbot.sh status [future]

Examples:
  scripts/tbot.sh ctl status
  scripts/tbot.sh ctl logs --tail 200
  scripts/tbot.sh ctl start --run-it
  scripts/tbot.sh json --ticker IBM --direction strategy.entrylong --orderRef r1 --contract stock --metric qty=500
  TBOT_WEBHOOK_URL="http://127.0.0.1:5001/webhook" RUN_IT=1 scripts/tbot.sh json --ticker NFLX --direction strategy.close --orderRef CloseNFLX50 --contract stock --metric qty=50 --key "WebhookReceived:123456"
EOF
    ;;
  *)
    echo "Unknown command: $cmd" >&2
    echo "Run: scripts/tbot.sh --help" >&2
    exit 2
    ;;
esac
```

### scripts/tbotctl.py

```python
#!/usr/bin/env python3
"""TBOT controller (operations only).

Responsibilities:
- start/stop/restart/status/logs for TradingBoat/TBOT runtime
- supports docker compose or systemd based on env MODE
- enforces explicit confirmation for mutating ops

This file is intentionally NOT responsible for JSON generation.
JSON generation lives in scripts/tbotjson.py.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from typing import List, Tuple


def require_run_it(action: str, run_it: bool) -> None:
    if run_it or os.getenv("RUN_IT") == "1":
        return
    raise SystemExit(
        f"[guard] '{action}' requires explicit confirmation: pass --run-it or set RUN_IT=1"
    )


def run(cmd: List[str], *, cwd: str | None = None) -> int:
    p = subprocess.run(cmd, cwd=cwd)
    return p.returncode


def docker_compose_base() -> Tuple[List[str], str]:
    compose_dir = os.getenv("COMPOSE_DIR", "")
    if not compose_dir:
        raise SystemExit(
            "COMPOSE_DIR is required when MODE=docker. "
            "Set it to the folder that contains docker-compose.yml (e.g. .../openclaw-on-tradingboat)."
        )

    # UX guardrails: help first-time users when .env is missing.
    compose_yml = os.path.join(compose_dir, "docker-compose.yml")
    if not os.path.exists(compose_yml):
        raise SystemExit(
            f"docker-compose.yml not found in COMPOSE_DIR: {compose_dir}\n"
            "Set COMPOSE_DIR to the openclaw-on-tradingboat folder."
        )

    env_path = os.path.join(compose_dir, ".env")
    if not os.path.exists(env_path):
        sample = os.path.join(compose_dir, ".env.sample")
        stable_dotenv = os.path.join(compose_dir, "stable", "tbot", "dotenv")
        hint = ""
        if os.path.exists(sample):
            hint = f"\nCreate it with:\n  cp {sample} {env_path}\nThen edit required fields (TWS_USERID, TWS_PASSWORD, etc.)."
        elif os.path.exists(stable_dotenv):
            hint = f"\nCreate it with:\n  cp {stable_dotenv} {env_path}\nThen edit required fields (TWS_USERID, TWS_PASSWORD, etc.)."
        raise SystemExit(
            f"Missing required env file: {env_path}\n"
            "This project uses docker compose variable interpolation, so .env is required."
            + hint
        )

    base: List[str] = ["docker", "compose"]
    project = os.getenv("COMPOSE_PROJECT", "")
    if project:
        base += ["--project-name", project]
    return base, compose_dir


def systemd_service() -> Tuple[List[str], str]:
    service = os.getenv("SERVICE_NAME", "")
    if not service:
        raise SystemExit("SERVICE_NAME is required when MODE=systemd")

    use_user = os.getenv("SYSTEMD_USER", "1") == "1"
    base = ["systemctl"]
    if use_user:
        base.append("--user")
    return base, service


def cmd_status(_: argparse.Namespace) -> int:
    mode = os.getenv("MODE", "docker")
    if mode == "docker":
        base, cwd = docker_compose_base()
        return run(base + ["ps"], cwd=cwd)

    base, service = systemd_service()
    return run(base + ["status", "--no-pager", service])


def cmd_logs(args: argparse.Namespace) -> int:
    mode = os.getenv("MODE", "docker")
    tail = str(args.tail)

    if mode == "docker":
        base, cwd = docker_compose_base()
        return run(base + ["logs", f"--tail={tail}"], cwd=cwd)

    service = os.getenv("SERVICE_NAME", "")
    if not service:
        raise SystemExit("SERVICE_NAME is required when MODE=systemd")

    use_user = os.getenv("SYSTEMD_USER", "1") == "1"
    cmd = ["journalctl"]
    if use_user:
        cmd.append("--user")
    cmd += ["-u", service, "-n", tail, "--no-pager"]
    return run(cmd)


def cmd_start(args: argparse.Namespace) -> int:
    require_run_it("start", args.run_it)
    mode = os.getenv("MODE", "docker")
    if mode == "docker":
        base, cwd = docker_compose_base()
        return run(base + ["up", "-d"], cwd=cwd)

    base, service = systemd_service()
    return run(base + ["start", service])


def cmd_stop(args: argparse.Namespace) -> int:
    require_run_it("stop", args.run_it)
    mode = os.getenv("MODE", "docker")
    if mode == "docker":
        base, cwd = docker_compose_base()
        return run(base + ["down"], cwd=cwd)

    base, service = systemd_service()
    return run(base + ["stop", service])


def cmd_restart(args: argparse.Namespace) -> int:
    require_run_it("restart", args.run_it)
    mode = os.getenv("MODE", "docker")
    if mode == "docker":
        base, cwd = docker_compose_base()
        rc = run(base + ["down"], cwd=cwd)
        if rc != 0:
            return rc
        return run(base + ["up", "-d"], cwd=cwd)

    base, service = systemd_service()
    return run(base + ["restart", service])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tbotctl", description="TBOT operations controller")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("status", help="Show docker/systemd status")

    logs_p = sub.add_parser("logs", help="Show recent logs")
    logs_p.add_argument("--tail", type=int, default=200)

    for name in ("start", "stop", "restart"):
        sp = sub.add_parser(name, help=f"{name} TradingBoat/TBOT runtime")
        sp.add_argument("--run-it", action="store_true", help="Required confirmation")

    return p


def main(argv: List[str]) -> int:
    p = build_parser()
    args = p.parse_args(argv)

    if not args.cmd:
        p.print_help()
        return 0

    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "logs":
        return cmd_logs(args)
    if args.cmd == "start":
        return cmd_start(args)
    if args.cmd == "stop":
        return cmd_stop(args)
    if args.cmd == "restart":
        return cmd_restart(args)

    raise SystemExit(f"Unknown command: {args.cmd}")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

### scripts/tbotjson.py

```python
#!/usr/bin/env python3
"""
TBOT / TradingBoat webhook JSON generator + sender (OpenClaw side).

Occam's razor version:
 - Build TBOT-compatible payload
 - Validate strictly against alert_webhook_schema.json
 - Fail fast if invalid

Behavior:
 - This command ALWAYS sends the generated, schema-validated JSON payload to TBOT.
 - Webhook endpoint is taken from (in order): --url, TBOT_WEBHOOK_URL, or defaults to http://127.0.0.1:5001/webhook.
 - Webhook key is taken from (in order): --key, WEBHOOK_KEY env var, or the runtime .env file (auto-discovered).
 - orderRef defaults to Close_<TICKER>_<QTY>_<epoch_ms> when omitted.
 - If --close <QTY> is provided, direction defaults to strategy.close and contract defaults to stock.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from hashlib import md5
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib import error, request

import jsonschema

# -------------------------------------------------------------------
# Schema (single source of truth)
# -------------------------------------------------------------------

SCHEMA_PATH = Path(__file__).parent / "schema" / "alert_webhook_schema.json"

# -------------------------------------------------------------------
# Runtime env discovery (.env)
# -------------------------------------------------------------------

_DEFAULT_WEBHOOK_URL = "http://127.0.0.1:5001/webhook"


def _parse_dotenv(path: Path) -> Dict[str, str]:
    """Minimal .env parser (KEY=VALUE, ignores comments/blank lines)."""
    out: Dict[str, str] = {}
    try:
        for raw in path.read_text().splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            if k:
                out[k] = v
    except FileNotFoundError:
        return {}
    return out


def _candidate_runtime_dirs() -> List[Path]:
    """Best-effort search order for the TBOT runtime folder."""
    cands: List[Path] = []

    # Explicit env
    for var in ("TBOT_COMPOSE_DIR", "COMPOSE_DIR"):
        val = os.getenv(var)
        if val:
            cands.append(Path(os.path.expanduser(val)))

    # Common OpenClaw workspace location
    home = Path.home()
    cands.append(home / ".openclaw" / "workspace" / "openclaw-on-tradingboat")

    # Current working directory and parents (useful when invoked from runtime)
    cwd = Path.cwd()
    cands.extend([cwd, cwd.parent, cwd.parent.parent])

    # De-dup while preserving order
    seen = set()
    out: List[Path] = []
    for p in cands:
        try:
            rp = p.resolve()
        except Exception:
            rp = p
        if rp in seen:
            continue
        seen.add(rp)
        out.append(p)
    return out


def _discover_runtime_env() -> Dict[str, str]:
    """Load the first .env we can find from candidate runtime dirs."""
    for d in _candidate_runtime_dirs():
        env_path = d / ".env"
        if env_path.exists() and env_path.is_file():
            return _parse_dotenv(env_path)
    return {}


def _resolve_webhook_url(cli_url: str) -> str:
    if cli_url:
        return cli_url
    env_url = os.getenv("TBOT_WEBHOOK_URL", "").strip()
    if env_url:
        return env_url
    return _DEFAULT_WEBHOOK_URL


def _resolve_webhook_key(cli_key: str) -> str:
    if cli_key:
        return cli_key
    env_key = os.getenv("WEBHOOK_KEY", "").strip()
    if env_key:
        return env_key

    dotenv = _discover_runtime_env()

    # Try common names used in runtime envs
    for k in ("WEBHOOK_KEY", "TBOT_WEBHOOK_KEY", "TVWB_KEY", "TV_WEBHOOK_KEY"):
        v = (dotenv.get(k) or "").strip()
        if v:
            return v

    # If no explicit key, generate from TVWB UNIQUE_KEY (env or .keyfile).
    unique_key = _resolve_unique_key(dotenv)
    if unique_key:
        return _generate_webhook_key(unique_key)

    # Fallback: any key-like var containing 'WEBHOOK' and 'KEY'
    for k, v in dotenv.items():
        if re.search(r"webhook", k, re.I) and re.search(r"key", k, re.I) and v.strip():
            return v.strip()

    return ""


def _resolve_unique_key(dotenv: Dict[str, str]) -> str:
    # Prefer explicit env var
    unique_key = os.getenv("TVWB_UNIQUE_KEY", "").strip()
    if unique_key:
        return unique_key

    # From runtime .env
    unique_key = (dotenv.get("TVWB_UNIQUE_KEY") or "").strip()
    if unique_key:
        return unique_key

    # From runtime .keyfile
    for d in _candidate_runtime_dirs():
        key_path = d / ".keyfile"
        if key_path.exists() and key_path.is_file():
            try:
                return key_path.read_text().strip()
            except Exception:
                continue
    return ""


def _generate_webhook_key(unique_key: str) -> str:
    # Must match TVWB event key format.
    digest = md5(f"WebhookReceived{unique_key}".encode()).hexdigest()[:6]
    return f"WebhookReceived:{digest}"


def _auto_order_ref(ticker: str, qty: int) -> str:
    return f"Close_{ticker}_{qty}_{int(time.time() * 1000)}"


def load_schema() -> Dict:
    if not SCHEMA_PATH.exists():
        raise SystemExit(f"Schema not found: {SCHEMA_PATH}")
    with SCHEMA_PATH.open() as f:
        return json.load(f)


def validate_schema(payload: Dict, schema: Dict) -> None:
    try:
        jsonschema.validate(payload, schema)
    except jsonschema.ValidationError as e:
        raise SystemExit(f"Schema validation failed: {e.message}")


def post_json(url: str, payload: Dict[str, Any]) -> Tuple[int, str]:
    data = json.dumps(payload).encode("utf-8")
    req = request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with request.urlopen(req) as resp:
            body = resp.read().decode("utf-8")
            return resp.status, body
    except error.HTTPError as e:
        body = e.read().decode("utf-8") if e.fp else ""
        return e.code, body


# -------------------------------------------------------------------
# Utilities
# -------------------------------------------------------------------

def parse_number(s: str) -> Any:
    try:
        if any(c in s.lower() for c in (".", "e")):
            return float(s)
        return int(s)
    except Exception:
        return s


def parse_metric(kv: str) -> Tuple[str, Any]:
    if "=" not in kv:
        raise SystemExit(f"Invalid metric '{kv}', expected name=value")
    name, value = kv.split("=", 1)
    name = name.strip()
    if not name:
        raise SystemExit(f"Invalid metric '{kv}', empty name")
    return name, parse_number(value.strip())


# -------------------------------------------------------------------
# Payload builder
# -------------------------------------------------------------------

def build_payload(args: argparse.Namespace) -> Dict[str, Any]:
    metrics: List[Dict[str, Any]] = []

    # If --close is used, inject qty metric and default direction/contract.
    if args.close is not None:
        # ensure qty metric exists (do not duplicate)
        has_qty = any(m.startswith("qty=") for m in args.metric)
        if not has_qty:
            args.metric.append(f"qty={int(args.close)}")
        if not args.direction:
            args.direction = "strategy.close"
        if not args.contract:
            args.contract = "stock"

    for m in args.metric:
        k, v = parse_metric(m)
        metrics.append({"name": k, "value": v})

    # Minimal, schema-safe defaults
    if not metrics:
        metrics = [
            {"name": "entry.limit", "value": 0},
            {"name": "entry.stop", "value": 0},
            {"name": "exit.limit", "value": 0},
            {"name": "exit.stop", "value": 0},
            {"name": "qty", "value": 1},
            {"name": "price", "value": 0},
        ]

    # Auto-generate orderRef if omitted.
    if not args.orderRef:
        # Determine qty for ref (default 1 if not present)
        qty_val = 1
        for mm in metrics:
            if mm.get("name") == "qty":
                try:
                    qty_val = int(mm.get("value"))
                except Exception:
                    qty_val = 1
                break
        args.orderRef = _auto_order_ref(args.ticker, qty_val)

    # Default contract if still empty
    if not args.contract:
        args.contract = "stock"

    return {
        "timestamp": int(time.time() * 1000),
        "ticker": args.ticker,
        "timeframe": args.timeframe,
        "currency": args.currency,
        "clientId": args.clientId,
        "key": args.key,
        "orderRef": args.orderRef,
        "contract": args.contract,
        "direction": args.direction,
        "metrics": metrics,
    }


def main() -> int:
    p = argparse.ArgumentParser(
        description="Generate schema-valid TBOT webhook JSON and send to TBOT webhook"
    )

    # Required by schema
    p.add_argument("--ticker", required=True)
    p.add_argument("--direction", default="")
    p.add_argument("--orderRef", default="")
    p.add_argument("--contract", default="")
    p.add_argument(
        "--close",
        type=int,
        default=None,
        help="Close position qty (sets strategy.close, contract stock, qty metric)",
    )

    # Defaults allowed by policy
    p.add_argument("--currency", default=os.getenv("DEFAULT_CURRENCY", "USD"))
    p.add_argument("--timeframe", default=os.getenv("DEFAULT_TIMEFRAME", "1D"))
    p.add_argument("--clientId", type=int, default=int(os.getenv("DEFAULT_CLIENT_ID", "1")))

    p.add_argument("--metric", action="append", default=[])
    p.add_argument("--key", default=os.getenv("WEBHOOK_KEY", ""))
    p.add_argument("-o", "--out", default="")
    p.add_argument("--url", default=os.getenv("TBOT_WEBHOOK_URL", ""), help="TBOT webhook URL (or set TBOT_WEBHOOK_URL)")

    args = p.parse_args()

    args.key = _resolve_webhook_key(args.key)
    if not args.key:
        raise SystemExit("Missing webhook key (set WEBHOOK_KEY or put it in the runtime .env)")

    schema = load_schema()
    payload = build_payload(args)

    # If user did not provide direction and did not use --close, assume close intent.
    if not args.direction:
        args.direction = "strategy.close"
        payload["direction"] = args.direction

    validate_schema(payload, schema)

    out = json.dumps(payload, indent=2)

    if args.out:
        Path(args.out).write_text(out + "\n")

    print(out)
    args.url = _resolve_webhook_url(args.url)
    if not args.url:
        raise SystemExit("Missing webhook URL (set TBOT_WEBHOOK_URL)")

    status_code, response_text = post_json(args.url, payload)
    print(f"SENT {status_code} {args.url}")
    if not (200 <= status_code <= 299):
        import sys
        print(f"ERROR response: {response_text}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/tbotstatus.py

```python
#!/usr/bin/env python3
"""TBOT status + discovery (read-only).

Purpose:
- Provide a *single* read-only probe endpoint that can infer where TBOT is running.
- Return structured JSON so OpenClaw can proceed without asking the user when possible.

This file MUST remain read-only:
- no start/stop/restart
- no writes
"""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
import subprocess
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple
from urllib.error import URLError
from urllib.request import Request, urlopen


def _run_capture(cmd: List[str], cwd: str | None = None) -> Tuple[int, str, str]:
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def _which_ok(bin_name: str) -> bool:
    rc, _, _ = _run_capture(["bash", "-lc", f"command -v {bin_name} >/dev/null 2>&1"])
    return rc == 0


@dataclass(frozen=True)
class ResolvedRuntime:
    mode: str  # "docker" | "systemd"
    compose_dir: str | None = None
    service_name: str | None = None
    systemd_user: int | None = None  # 1 or 0
    confidence: float = 0.0
    reason: str = ""

    def to_json(self) -> Dict[str, Any]:
        return {
            "mode": self.mode,
            "compose_dir": self.compose_dir,
            "service_name": self.service_name,
            "systemd_user": self.systemd_user,
            "confidence": self.confidence,
            "reason": self.reason,
        }


def _env_contract_probe() -> Optional[ResolvedRuntime]:
    mode = os.getenv("MODE", "").strip()
    if not mode:
        return None

    if mode == "docker":
        compose_dir = os.getenv("COMPOSE_DIR", "").strip()
        if compose_dir:
            return ResolvedRuntime(
                mode="docker",
                compose_dir=compose_dir,
                confidence=1.0,
                reason="MODE and COMPOSE_DIR set in environment",
            )
        return ResolvedRuntime(
            mode="docker",
            compose_dir=None,
            confidence=0.4,
            reason="MODE=docker set, but COMPOSE_DIR missing",
        )

    if mode == "systemd":
        service = os.getenv("SERVICE_NAME", "").strip()
        sys_user = 1 if os.getenv("SYSTEMD_USER", "1") == "1" else 0
        if service:
            return ResolvedRuntime(
                mode="systemd",
                service_name=service,
                systemd_user=sys_user,
                confidence=1.0,
                reason="MODE and SERVICE_NAME set in environment",
            )
        return ResolvedRuntime(
            mode="systemd",
            service_name=None,
            systemd_user=sys_user,
            confidence=0.4,
            reason="MODE=systemd set, but SERVICE_NAME missing",
        )

    # Unknown MODE value
    return ResolvedRuntime(
        mode=mode,
        confidence=0.2,
        reason="Unknown MODE value in environment",
    )


def _find_compose_files(start_dir: Path, max_depth: int = 4) -> List[Path]:
    # Read-only heuristic: look for docker-compose/compose files nearby.
    names = {"docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml"}
    results: List[Path] = []

    def depth(p: Path) -> int:
        try:
            return len(p.relative_to(start_dir).parts)
        except Exception:
            return 999

    for p in start_dir.rglob("*"):
        if p.is_file() and p.name in names:
            d = depth(p)
            if d <= max_depth:
                results.append(p)
    return results


def _docker_compose_probe(repo_root: Path) -> List[ResolvedRuntime]:
    out: List[ResolvedRuntime] = []
    if not _which_ok("docker"):
        return out

    # Prefer compose files near this repo (common dev setup).
    candidates = _find_compose_files(repo_root.parent, max_depth=4)

    def score_path(p: Path) -> float:
        """Heuristic preference:
        - Prefer openclaw-on-tradingboat
        - De-prioritize ib-gateway-docker
        - Prefer shallower paths (closer to repo_root.parent)
        """
        s = 0.0
        parts = [x.lower() for x in p.parts]
        joined = "/".join(parts)
        if "openclaw-on-tradingboat" in joined:
            s += 10.0
        if "ib-gateway-docker" in joined:
            s -= 5.0
        # Shallower is better
        try:
            depth = len(p.relative_to(repo_root.parent).parts)
        except Exception:
            depth = 999
        s -= float(depth) * 0.25
        return s

    # Sort by preference so the most likely compose dir becomes the top candidate.
    candidates = sorted(candidates, key=score_path, reverse=True)

    for f in candidates:
        compose_dir = str(f.parent)
        # Validate compose config is parseable (read-only).
        rc, _, _ = _run_capture(["docker", "compose", "-f", str(f), "config"])
        if rc == 0:
            # Confidence reflects that we found a parseable compose file; boost if it matches preferred stack.
            conf = 0.6
            low = str(f).lower()
            if "openclaw-on-tradingboat" in low:
                conf = 0.8
            if "ib-gateway-docker" in low:
                conf = 0.45

            out.append(
                ResolvedRuntime(
                    mode="docker",
                    compose_dir=compose_dir,
                    confidence=conf,
                    reason=f"Found compose file: {f}",
                )
            )

    return out


def _docker_ps_probe() -> List[ResolvedRuntime]:
    out: List[ResolvedRuntime] = []
    if not _which_ok("docker"):
        return out

    rc, stdout, _ = _run_capture(["docker", "ps", "--format", "{{.Names}}\t{{.Image}}"])
    if rc != 0:
        return out

    hits = []
    for line in stdout.splitlines():
        low = line.lower()
        # Match common container names in openclaw-on-tradingboat
        if any(k in low for k in ("tbot", "tradingboat", "tvwb", "ib-gateway", "ibgateway", "redis-on-tradingboat")):
            hits.append(line)

    if hits:
        out.append(
            ResolvedRuntime(
                mode="docker",
                confidence=0.5,
                reason=f"Found running containers matching tbot/tradingboat/tvwb: {hits[:5]}",
            )
        )
    return out


def _systemd_probe() -> List[ResolvedRuntime]:
    out: List[ResolvedRuntime] = []
    if not _which_ok("systemctl"):
        return out

    # Probe --user first (most common for OpenClaw-style daemons).
    for sys_user in (1, 0):
        cmd = ["systemctl"]
        if sys_user == 1:
            cmd.append("--user")
        cmd += ["list-units", "--type=service", "--all", "--no-pager"]

        rc, stdout, _ = _run_capture(cmd)
        if rc != 0:
            continue

        services = []
        for line in stdout.splitlines():
            low = line.lower()
            if any(k in low for k in ("tbot", "tradingboat", "tvwb")):
                # First column tends to be service name.
                parts = line.split()
                if parts:
                    services.append(parts[0])

        # Deduplicate
        services = sorted(set(services))
        for s in services:
            out.append(
                ResolvedRuntime(
                    mode="systemd",
                    service_name=s,
                    systemd_user=sys_user,
                    confidence=0.55,
                    reason=f"Matched systemd unit listing (SYSTEMD_USER={sys_user})",
                )
            )
    return out


def discover(repo_root: Path) -> Dict[str, Any]:
    env_hint = _env_contract_probe()

    candidates: List[ResolvedRuntime] = []
    if env_hint is not None:
        # If env provides a fully resolved config, return it as selected.
        if env_hint.confidence >= 0.99 and (
            (env_hint.mode == "docker" and env_hint.compose_dir)
            or (env_hint.mode == "systemd" and env_hint.service_name)
        ):
            return {
                "selected": env_hint.to_json(),
                "candidates": [],
                "needs_input": False,
                "how_to_use": _how_to_use(env_hint),
            }
        # Otherwise keep it as a candidate/hint and continue probing.
        candidates.append(env_hint)

    candidates.extend(_docker_compose_probe(repo_root))
    candidates.extend(_docker_ps_probe())
    candidates.extend(_systemd_probe())

    # Pick highest confidence *with required fields present*.
    best: Optional[ResolvedRuntime] = None
    for c in candidates:
        ok = (c.mode == "docker" and c.compose_dir) or (c.mode == "systemd" and c.service_name)
        if not ok:
            continue
        if best is None or c.confidence > best.confidence:
            best = c

    # If multiple plausible docker compose dirs exist, keep them as candidates.
    needs_input = best is None

    return {
        "selected": best.to_json() if best else None,
        "candidates": [c.to_json() for c in candidates],
        "needs_input": needs_input,
        "ask_user": (
            "Provide COMPOSE_DIR (folder containing docker-compose.yml/compose.yaml) "
            "or SERVICE_NAME (+ SYSTEMD_USER=1/0) if discovery is ambiguous."
        )
        if needs_input
        else None,
        "how_to_use": _how_to_use(best) if best else None,
    }


def _how_to_use(rt: Optional[ResolvedRuntime]) -> Dict[str, str] | None:
    if rt is None:
        return None
    if rt.mode == "docker" and rt.compose_dir:
        return {
            "status": f'MODE=docker COMPOSE_DIR="{rt.compose_dir}" bash scripts/tbot.sh ctl status',
            "logs": f'MODE=docker COMPOSE_DIR="{rt.compose_dir}" bash scripts/tbot.sh ctl logs --tail 200',
        }
    if rt.mode == "systemd" and rt.service_name is not None and rt.systemd_user is not None:
        return {
            "status": (
                f'MODE=systemd SERVICE_NAME="{rt.service_name}" SYSTEMD_USER="{rt.systemd_user}" '
                "bash scripts/tbot.sh ctl status"
            ),
            "logs": (
                f'MODE=systemd SERVICE_NAME="{rt.service_name}" SYSTEMD_USER="{rt.systemd_user}" '
                "bash scripts/tbot.sh ctl logs --tail 200"
            ),
        }
    return None


def cmd_discover(_: argparse.Namespace) -> int:
    repo_root = Path(__file__).resolve().parent
    result = discover(repo_root)
    print(json.dumps(result, indent=2))
    return 0


def _resolve_db_path(cli_path: str | None) -> str:
    if cli_path:
        return cli_path
    env_path = os.getenv("TBOT_DB_PATH", "").strip()
    if env_path:
        return env_path
    env_office = os.getenv("TBOT_DB_OFFICE", "").strip()
    if env_office:
        return env_office
    return ""


def _connect_db_ro(path: str) -> sqlite3.Connection:
    if not path:
        raise SystemExit(
            "DB path not provided. Set TBOT_DB_PATH or TBOT_DB_OFFICE or pass --db-path."
        )
    if not Path(path).exists():
        raise SystemExit(
            f"DB file not found: {path}\n"
            "If TBOT runs in Docker, bind-mount its DB directory to the host first."
        )
    # Enforce read-only connection.
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True)


def _query_rows(conn: sqlite3.Connection, sql: str, params: Tuple[Any, ...]) -> List[Dict[str, Any]]:
    conn.row_factory = sqlite3.Row
    cur = conn.execute(sql, params)
    rows = cur.fetchall()
    return [{k: row[k] for k in row.keys()} for row in rows]


def _fmt_money(v: Any) -> str:
    try:
        return f"{float(v):,.2f}"
    except Exception:
        return str(v)


def _fmt_num(v: Any) -> str:
    try:
        f = float(v)
        if f.is_integer():
            return str(int(f))
        return f"{f:,.4f}".rstrip("0").rstrip(".")
    except Exception:
        return str(v)


def _format_table(headers: List[str], rows: Iterable[List[str]]) -> str:
    rows_list = [headers] + [list(r) for r in rows]
    widths = [0] * len(headers)
    for row in rows_list:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(str(cell)))
    lines: List[str] = []
    lines.append(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(headers)))
    lines.append("-+-".join("-" * w for w in widths))
    for row in rows_list[1:]:
        lines.append(" | ".join(str(cell).ljust(widths[i]) for i, cell in enumerate(row)))
    return "\n".join(lines)


def _summary_portfolio(rows: List[Dict[str, Any]]) -> str:
    headers = ["TICKER", "POS", "MRKVAL", "UnrealPnL", "AVGPX", "TV_PX", "STATUS"]
    table_rows: List[List[str]] = []
    totals = defaultdict(float)
    for r in rows:
        totals["mrkvalue"] += float(r.get("mrkvalue") or 0)
        totals["unrealizedpnl"] += float(r.get("unrealizedpnl") or 0)
        totals["realizedpnl"] += float(r.get("realizedpnl") or 0)
        table_rows.append(
            [
                str(r.get("ticker", "")),
                _fmt_num(r.get("position", "")),
                _fmt_money(r.get("mrkvalue", "")),
                _fmt_money(r.get("unrealizedpnl", "")),
                _fmt_num(r.get("avgprice", "")),
                _fmt_num(r.get("tv_price", "")),
                str(r.get("orderstatus", "")),
            ]
        )
    out = []
    out.append("Totals:")
    out.append(f"- Market value: {_fmt_money(totals['mrkvalue'])}")
    out.append(f"- Unrealized PnL: {_fmt_money(totals['unrealizedpnl'])}")
    out.append(f"- Realized PnL: {_fmt_money(totals['realizedpnl'])}")
    out.append("")
    out.append(_format_table(headers, table_rows))
    return "\n".join(out)


def _summary_orders(rows: List[Dict[str, Any]]) -> str:
    headers = [
        "TBOT_TIME",
        "ORD_TIME",
        "TICKER",
        "TV_Close",
        "ACTION",
        "TYPE",
        "QTY",
        "LIMIT",
        "STOP",
        "ORDERID",
        "ORDERREF",
        "STATUS",
        "POS",
        "MRKVAL",
        "AVGF",
        "UnrealPnL",
        "RealPnL",
    ]
    table_rows: List[List[str]] = []
    totals = defaultdict(float)
    for r in rows:
        totals["mrkvalue"] += float(r.get("mrkvalue") or 0)
        totals["unrealizedpnl"] += float(r.get("unrealizedpnl") or 0)
        totals["realizedpnl"] += float(r.get("realizedpnl") or 0)
        table_rows.append(
            [
                str(r.get("uniquekey", "")),
                str(r.get("timestamp", "")),
                str(r.get("ticker", "")),
                _fmt_num(r.get("tv_price", "")),
                str(r.get("action", "")),
                str(r.get("ordertype", "")),
                _fmt_num(r.get("qty", "")),
                _fmt_num(r.get("lmtprice", "")),
                _fmt_num(r.get("auxprice", "")),
                str(r.get("orderid", "")),
                str(r.get("orderref", "")),
                str(r.get("orderstatus", "")),
                _fmt_num(r.get("position", "")),
                _fmt_money(r.get("mrkvalue", "")),
                _fmt_num(r.get("avgfillprice", "")),
                _fmt_money(r.get("unrealizedpnl", "")),
                _fmt_money(r.get("realizedpnl", "")),
            ]
        )
    out = []
    out.append("Totals:")
    out.append(f"- Market value: {_fmt_money(totals['mrkvalue'])}")
    out.append(f"- Unrealized PnL: {_fmt_money(totals['unrealizedpnl'])}")
    out.append(f"- Realized PnL: {_fmt_money(totals['realizedpnl'])}")
    out.append("")
    out.append(_format_table(headers, table_rows))
    return "\n".join(out)


def _summary_alerts(rows: List[Dict[str, Any]]) -> str:
    headers = [
        "TV_TIME",
        "TBOT_TIME",
        "TICKER",
        "DIRECTION",
        "QTY",
        "ORDERREF",
        "ALERTSTAT",
        "ENTLMT",
        "ENTSTP",
        "EXTLMT",
        "EXTSTP",
        "PRICE",
    ]
    table_rows = [
        [
            str(r.get("tv_timestamp", "")),
            str(r.get("uniquekey", "")),
            str(r.get("ticker", "")),
            str(r.get("direction", "")),
            _fmt_num(r.get("qty", "")),
            str(r.get("orderref", "")),
            str(r.get("alertstatus", "")),
            _fmt_num(r.get("entrylimit", "")),
            _fmt_num(r.get("entrystop", "")),
            _fmt_num(r.get("exitlimit", "")),
            _fmt_num(r.get("exitstop", "")),
            _fmt_num(r.get("tv_price", "")),
        ]
        for r in rows
    ]
    return _format_table(headers, table_rows)


def _summary_errors(rows: List[Dict[str, Any]]) -> str:
    headers = ["TBOT_TIME", "REQID", "ERRCODE", "SYMBOL", "ERRSTR"]
    table_rows = [
        [
            str(r.get("timestamp", "")),
            str(r.get("reqid", "")),
            str(r.get("errcode", "")),
            str(r.get("symbol", "")),
            str(r.get("errstr", "")),
        ]
        for r in rows
    ]
    return _format_table(headers, table_rows)


def _summary_tbot(rows: List[Dict[str, Any]]) -> str:
    headers = [
        "TV_TIME",
        "TBOT_TIME",
        "ORD_TIME",
        "TICKER",
        "TV_$",
        "AVG_$",
        "DIRECTION",
        "ACT",
        "TYPE",
        "QTY",
        "POS",
        "O_REF",
        "STATUS",
    ]
    table_rows = [
        [
            str(r.get("tv_timestamp", "")),
            str(r.get("uniquekey", "")),
            str(r.get("timestamp", "")),
            str(r.get("ticker", "")),
            _fmt_num(r.get("tv_price", "")),
            _fmt_num(r.get("avgprice", "")),
            str(r.get("direction", "")),
            str(r.get("action", "")),
            str(r.get("ordertype", "")),
            _fmt_num(r.get("qty", "")),
            _fmt_num(r.get("position", "")),
            str(r.get("orderref", "")),
            str(r.get("orderstatus", "")),
        ]
        for r in rows
    ]
    return _format_table(headers, table_rows)


def cmd_db(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    conn = _connect_db_ro(db_path)

    limit = int(args.limit)
    if limit <= 0 or limit > 5000:
        raise SystemExit("--limit must be between 1 and 5000")

    if args.table == "orders":
        sql = "SELECT * FROM TBOTORDERS ORDER BY rowid DESC LIMIT ?"
        rows = _query_rows(conn, sql, (limit,))
    elif args.table == "alerts":
        sql = "SELECT * FROM TBOTALERTS ORDER BY rowid DESC LIMIT ?"
        rows = _query_rows(conn, sql, (limit,))
    elif args.table == "errors":
        sql = "SELECT * FROM TBOTERRORS ORDER BY rowid DESC LIMIT ?"
        rows = _query_rows(conn, sql, (limit,))
    elif args.table == "tbot":
        sql = (
            "SELECT "
            "TBOTORDERS.timestamp, "
            "TBOTORDERS.uniquekey, "
            "TBOTALERTS.tv_timestamp, "
            "TBOTALERTS.ticker, "
            "TBOTALERTS.tv_price, "
            "TBOTORDERS.avgprice, "
            "TBOTALERTS.direction, "
            "TBOTORDERS.action, "
            "TBOTORDERS.ordertype, "
            "TBOTORDERS.qty, "
            "TBOTORDERS.position, "
            "TBOTALERTS.orderref, "
            "TBOTORDERS.orderstatus "
            "FROM TBOTORDERS INNER JOIN TBOTALERTS "
            "ON TBOTALERTS.orderref = TBOTORDERS.orderref "
            "AND TBOTALERTS.uniquekey = TBOTORDERS.uniquekey "
            "ORDER BY TBOTORDERS.uniquekey DESC "
            "LIMIT ?"
        )
        rows = _query_rows(conn, sql, (limit,))
    else:
        raise SystemExit(f"Unknown table: {args.table}")

    if args.format == "json":
        print(json.dumps({"data": rows}, indent=2))
        return 0
    if args.table == "orders":
        print(_summary_orders(rows))
        return 0
    if args.table == "alerts":
        print(_summary_alerts(rows))
        return 0
    if args.table == "errors":
        print(_summary_errors(rows))
        return 0
    if args.table == "tbot":
        print(_summary_tbot(rows))
        return 0
    raise SystemExit(f"Unknown table: {args.table}")


def cmd_portfolio(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    conn = _connect_db_ro(db_path)
    limit = int(args.limit)
    if limit <= 0 or limit > 5000:
        raise SystemExit("--limit must be between 1 and 5000")

    sql = (
        "SELECT * FROM TBOTORDERS "
        "WHERE orderstatus = 'Portfolio' "
        "ORDER BY rowid DESC LIMIT ?"
    )
    rows = _query_rows(conn, sql, (limit,))

    if args.format == "json":
        print(json.dumps({"data": rows}, indent=2))
        return 0
    print(_summary_portfolio(rows))
    return 0


def cmd_errors(args: argparse.Namespace) -> int:
    db_path = _resolve_db_path(args.db_path)
    conn = _connect_db_ro(db_path)
    limit = int(args.limit)
    if limit <= 0 or limit > 5000:
        raise SystemExit("--limit must be between 1 and 5000")

    sql = "SELECT * FROM TBOTERRORS ORDER BY rowid DESC LIMIT ?"
    rows = _query_rows(conn, sql, (limit,))

    if args.group:
        # Group by errcode + errstr for quick diagnosis.
        counts: Dict[str, int] = defaultdict(int)
        for r in rows:
            key = f"{r.get('errcode')} | {r.get('errstr')}"
            counts[key] += 1
        headers = ["COUNT", "ERRCODE | ERRSTR"]
        table_rows = [[str(v), k] for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]
        print(_format_table(headers, table_rows))
        return 0

    if args.format == "json":
        print(json.dumps({"data": rows}, indent=2))
        return 0
    print(_summary_errors(rows))
    return 0


def _http_get_json(url: str, timeout_s: int = 4) -> Tuple[int, Optional[Dict[str, Any]], str]:
    try:
        req = Request(url, headers={"User-Agent": "openclaw-skill-tbot-controller"})
        with urlopen(req, timeout=timeout_s) as resp:
            status = getattr(resp, "status", 200)
            body = resp.read().decode("utf-8", errors="replace")
            try:
                return status, json.loads(body), ""
            except Exception:
                return status, None, body[:200]
    except URLError as e:
        return 0, None, str(e)


def cmd_health(args: argparse.Namespace) -> int:
    base = args.base_url.rstrip("/")
    endpoints = ["/orders/data", "/tbot/data"]
    rows_out: List[List[str]] = []
    for ep in endpoints:
        url = f"{base}{ep}"
        status, data, extra = _http_get_json(url, timeout_s=args.timeout)
        if status == 0:
            rows_out.append([ep, "ERR", extra or "connection error", "-"])
            continue
        if isinstance(data, dict) and "data" in data and isinstance(data["data"], list):
            rows_out.append([ep, str(status), "ok", str(len(data["data"]))])
        else:
            rows_out.append([ep, str(status), "non-json", extra or "-"])
    print(_format_table(["ENDPOINT", "STATUS", "RESULT", "ROWS"], rows_out))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tbotstatus", description="TBOT read-only probe & discovery")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("discover", help="Infer MODE/COMPOSE_DIR/SERVICE_NAME (read-only)")
    db = sub.add_parser("db", help="Read TBOT sqlite DB (read-only)")
    db.add_argument(
        "--table",
        required=True,
        choices=["orders", "alerts", "errors", "tbot"],
        help="Which dataset to read",
    )
    db.add_argument("--format", choices=["json", "summary"], default="json")
    db.add_argument("--limit", type=int, default=100)
    db.add_argument("--db-path", help="Override DB path (defaults to TBOT_DB_PATH or TBOT_DB_OFFICE)")

    portfolio = sub.add_parser("portfolio", help="Portfolio snapshot from TBOTORDERS (read-only)")
    portfolio.add_argument("--format", choices=["json", "summary"], default="summary")
    portfolio.add_argument("--limit", type=int, default=200)
    portfolio.add_argument("--db-path", help="Override DB path (defaults to TBOT_DB_PATH or TBOT_DB_OFFICE)")

    errors = sub.add_parser("errors", help="Tail TBOT errors (read-only)")
    errors.add_argument("--format", choices=["json", "summary"], default="summary")
    errors.add_argument("--limit", type=int, default=200)
    errors.add_argument("--group", action="store_true", help="Group by errcode+errstr")
    errors.add_argument("--db-path", help="Override DB path (defaults to TBOT_DB_PATH or TBOT_DB_OFFICE)")

    health = sub.add_parser("health", help="HTTP health checks for TBOT UI (read-only)")
    health.add_argument("--base-url", default="http://127.0.0.1:5001")
    health.add_argument("--timeout", type=int, default=4)
    return p


def main(argv: List[str]) -> int:
    p = build_parser()
    args = p.parse_args(argv)

    if not args.cmd:
        p.print_help()
        return 0

    if args.cmd == "discover":
        return cmd_discover(args)
    if args.cmd == "db":
        return cmd_db(args)
    if args.cmd == "portfolio":
        return cmd_portfolio(args)
    if args.cmd == "errors":
        return cmd_errors(args)
    if args.cmd == "health":
        return cmd_health(args)

    raise SystemExit(f"Unknown command: {args.cmd}")


if __name__ == "__main__":
    raise SystemExit(main(os.sys.argv[1:]))
```

