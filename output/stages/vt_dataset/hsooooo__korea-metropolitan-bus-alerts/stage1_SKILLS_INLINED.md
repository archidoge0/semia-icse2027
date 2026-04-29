---
name: korea-metropolitan-bus-alerts
description: Create and manage scheduled bus arrival alerts using Korea TAGO (국토교통부) OpenAPI and Clawdbot cron. Use when a user wants to register weekday/weekend schedules like "평일 오전 7시, <정류소명>, <노선들>" and receive automatic arrival summaries via their configured Gateway messaging (DM only).
metadata:
  {
    "openclaw": {
      "emoji": "🚌",
      "requires": {
        "env": ["TAGO_SERVICE_KEY"],
        "bins": ["python3", "systemctl"],
        "optionalBins": ["clawdbot"]
      },
      "primaryEnv": "TAGO_SERVICE_KEY"
    }
  }
---

# 수도권 버스 도착 알림 (Clawdbot cron)

Scheduled bus arrival alerts powered by **국토교통부 TAGO OpenAPI**.

This skill is designed for users running **Clawdbot Gateway + Clawdbot cron**. Users register rules like:
- "평일 오전 7시, 인천 한빛초등학교, 535"
- "평일 오후 5시30분, 고양 향동초등학교, 730, 503"

Then the system sends arrival summaries to the **registering user (DM)** on schedule.

> Note (MVP): stop resolution is done via **stop name search** (cityCode + keyword). GPS-based nearby lookup exists but may return 0 results depending on key/region.

## Prerequisites
- A running Clawdbot Gateway (Telegram/Slack/etc. already configured)
- Clawdbot cron enabled/usable
- A data.go.kr API key for TAGO
- (setup 자동화 사용 시) `systemctl --user` 가 동작하는 환경 (systemd user service)
- (rule_wizard에서 cron 등록까지 하려면) `clawdbot` CLI

## One-time setup: TAGO API key
You must set a TAGO service key in your environment (never commit or paste it into markdown).

Recommended env var:
- `TAGO_SERVICE_KEY`

### Option A (fastest): one-off test in your current shell
Good for quick manual tests; **cron jobs will NOT inherit this** unless the Gateway service has it.

```bash
export TAGO_SERVICE_KEY='...'
```

### Option B (recommended): one-command setup (auto-detect systemd unit)
This is the most “set it once and forget it” flow.

Run:
```bash
python3 korea-metropolitan-bus-alerts/scripts/setup.py
```

If your network blocks the endpoint or TAGO returns 403 during the smoke test, you can still complete setup:
```bash
python3 korea-metropolitan-bus-alerts/scripts/setup.py --skip-smoke
```

It will:
- Auto-detect your Gateway systemd user service (supports custom unit names)
- Prompt for `TAGO_SERVICE_KEY` (hidden input)
- Save it to `~/.clawdbot/secrets/tago.env` (chmod 600)
- Write a systemd override to load that env file
- Restart the Gateway
- Run a small TAGO smoke test

(Advanced/manual) If you prefer shell scripts, `korea-metropolitan-bus-alerts/scripts/set_tago_key.sh` is still available, but `setup.py` is the recommended UX.

### Safety notes
- Never commit `.env` / `tago.env`.
- Avoid sharing outputs of `docker compose config` or similar commands that may print env values.

## Quick start

### A) Test TAGO connectivity (manual)
```bash
export TAGO_SERVICE_KEY='...'
python3 korea-metropolitan-bus-alerts/scripts/tago_bus_alert.py nearby-stops --lat 37.5665 --long 126.9780
```

### B) Register an alert rule (interactive)
Tell the agent something like:
- "평일 07:00, 인천 한빛초등학교, 535 알림 등록해줘"

If the stop name is ambiguous (e.g., opposite side of road), the agent MUST ask a follow-up question to pick the correct direction/stop candidate before creating the rule.

### C) List rules
- "버스 알림 목록 보여줘"

### D) Delete a rule
- "버스 알림 3번 삭제해줘" (confirm before delete)

### E) Test a rule (run now)
- "방금 등록한 규칙 테스트해줘" (one-time message)

## Supported schedule expressions (MVP)
- 매일 HH:MM
- 평일 HH:MM
- 주말 HH:MM

(Phase 2: arbitrary cron expressions)

## Cron implementation notes
- Use isolated cron jobs (`sessionTarget: isolated`) + `deliver: true`.
- Delivery is **DM-only** to the registering user.
- See `references/cron_recipe.md` and `scripts/cron_builder.py`.

### Interactive registration helper (server-side)
For integration testing (and for power users), use:
- `scripts/rule_wizard.py register`

It will:
1) Ask for schedule/time/routes
2) Resolve stop candidates via GPS nearby lookup (direction disambiguation)
3) Generate the job JSON
4) Optionally call `clawdbot cron add` to register it

## Data source
Single provider only (MVP):
- 정류장 조회: BusSttnInfoInqireService (15098534)
- 도착 조회: ArvlInfoInqireService (15098530)

## Safety / Security
- Never write API keys/tokens/passwords into markdown files.
- For browser automation on logged-in pages: require explicit user confirmation.
- For destructive operations (cron delete): confirm before acting.
- DM-only delivery (MVP): do not broadcast to groups/channels.

## Implementation notes
- Prefer scripts under `scripts/` for deterministic behavior.
- Put detailed API field mappings in `references/api_reference.md`.

### Deterministic helper script
Use `scripts/tago_bus_alert.py` for deterministic TAGO lookups:
- `nearby-stops` (GPS → stop candidates)
- `arrivals` (cityCode+nodeId → arrivals; optional route filtering)

## [Additional Markdown]

### references/api_reference.md

# TAGO API Reference (Bus alerts)

This skill uses Korea MOLIT TAGO OpenAPI via data.go.kr.

**Never write API keys/serviceKey values into this repository.**

## Stop info (정류장 조회)
Dataset: `국토교통부_(TAGO)_버스정류소정보` (15098534)

Example operation (nearby stops by GPS):
- Base: `https://apis.data.go.kr/1613000/BusSttnInfoInqireService`
- Path: `/getCrdntPrxmtSttnList`
- Required: `serviceKey`, `gpsLati`, `gpsLong`
- Useful response fields: `nodeid`, `nodenm`, `citycode`, `gpslati`, `gpslong`

## Arrival info (도착 정보)
Dataset: `국토교통부_(TAGO)_버스도착정보` (15098530)

Stop-based arrival list:
- Base: `https://apis.data.go.kr/1613000/ArvlInfoInqireService`
- Path: `/getSttnAcctoArvlPrearngeInfoList`
- Required: `serviceKey`, `cityCode`, `nodeId`
- Useful response fields:
  - `routeno` (노선 번호)
  - `arrtime` (도착예상시간, seconds)
  - `arrprevstationcnt` (몇 정거장 전)
  - `routeid` (노선ID)
  - `nodenm` (정류소명)

## Notes
- City codes are required; if only stop name is provided, you may need to search/resolve `cityCode`.
- Some stop names have multiple directions (road sides). Confirm with the user before creating a scheduled rule.

### references/cron_recipe.md

# Cron recipe (Clawdbot)

This skill targets **Clawdbot cron users**.

## Recommended approach
- Use **isolated** cron jobs (`sessionTarget: isolated`) so runs do not pollute the main chat.
- Set `payload.kind = "agentTurn"` and `payload.deliver = true`.
- Set delivery to the **registering user DM** at registration time.

## Schedule mapping (MVP)
- 매일 HH:MM  → `M H * * *`
- 평일 HH:MM  → `M H * * 1-5`
- 주말 HH:MM  → `M H * * 0,6`

## Helper
`scripts/cron_builder.py` can generate a job JSON payload once you have resolved:
- `cityCode`
- `nodeId`
- `routes`

The registering agent should then apply:
- `payload.channel` and `payload.to` (DM target)

## Safety
- Cron delete is destructive → confirm before acting.
- Never put API keys into markdown or cron job text.

### scripts/README.md

# Scripts

- `tago_api.py`: HTTP helpers.
- `tago_bus_alert.py`: Minimal CLI helpers to query TAGO and format arrivals.
- `cron_builder.py`: Build cron job JSON (schedule + stop + routes → job payload).
- `rule_wizard.py`: Interactive rule registration that can call `clawdbot cron add`.

**No secrets** in this repo. Set `TAGO_SERVICE_KEY` in your environment.

Examples:

```bash
export TAGO_SERVICE_KEY='...'
python3 tago_bus_alert.py nearby-stops --lat 37.5665 --long 126.9780
python3 tago_bus_alert.py arrivals --city 25 --node DJB8001793 --routes 535,730

# (Recommended) one-command setup
python3 setup.py

# (Manual) save key once (interactive)
./set_tago_key.sh
source ~/.clawdbot/secrets/tago.env

# Interactive registration (creates a cron job)
python3 rule_wizard.py register
```

# Interactive registration (creates a cron job)
python3 rule_wizard.py register
```

### scripts/city_codes.md

# TAGO cityCode notes (placeholder)

TAGO APIs often require a `cityCode` (e.g., 25, 37060, ...).

In MVP we ask the user to provide the city code.

TODO: add a small lookup table or an API-based resolver.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hsooooo",
  "slug": "korea-metropolitan-bus-alerts",
  "displayName": "Korea metropolitan bus alerts",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770978608074,
    "commit": "https://github.com/openclaw/skills/commit/df44cc86db4cfce2a190567b5b5a816cb0a3f28f"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1769668483902,
      "commit": "https://github.com/clawdbot/skills/commit/2a813df28b87db494e6ad8835ea1f93dd7ec5391"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1769783452313,
      "commit": "https://github.com/clawdbot/skills/commit/c80b0554c8c8230c7b13a5f85bc945472e9c8ae4"
    }
  ]
}
```

### scripts/cron_builder.py

```python
#!/usr/bin/env python3
"""cron_builder.py

Generate Clawdbot cron job JSON for scheduled TAGO bus alerts.

Why: ClawdHub skills should be deterministic and portable. This script creates a
job payload that a Clawdbot agent (or user) can pass to `clawdbot cron add`.

Inputs (resolved values):
- schedule: one of {daily, weekday, weekend} + HH:MM
- stop: TAGO cityCode + nodeId (direction already disambiguated)
- routes: route numbers (list)

Security:
- Do NOT embed TAGO_SERVICE_KEY.

Usage:
  python3 cron_builder.py build-job \
    --name "평일 07:00 한빛초 535" \
    --schedule weekday --time 07:00 \
    --city 25 --node DJB8001793 \
    --routes 535,730

Outputs:
- JSON job object (for clawdbot cron add tool/CLI)

Note:
- Delivery target (channel/to) should be filled by the agent at registration
  time to ensure DM-only delivery to the registering user.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class ScheduleSpec:
    kind: str  # daily|weekday|weekend
    hh: int
    mm: int
    tz: str = "Asia/Seoul"

    def to_cron(self) -> str:
        # 5-field cron: minute hour day month dayOfWeek
        dow = "*"
        if self.kind == "weekday":
            dow = "1-5"
        elif self.kind == "weekend":
            dow = "0,6"
        return f"{self.mm} {self.hh} * * {dow}"


def parse_time(s: str) -> tuple[int, int]:
    m = re.match(r"^(\d{1,2}):(\d{2})$", s.strip())
    if not m:
        raise ValueError("time must be HH:MM")
    hh = int(m.group(1))
    mm = int(m.group(2))
    if hh < 0 or hh > 23 or mm < 0 or mm > 59:
        raise ValueError("invalid time")
    return hh, mm


def parse_routes(s: str) -> List[str]:
    parts = [p.strip() for p in (s or "").split(",") if p.strip()]
    if not parts:
        raise ValueError("routes required")
    return parts


def build_prompt(city: str, node: str, routes: List[str]) -> str:
    routes_csv = ",".join(routes)
    # The agent will run the deterministic script and then output a clean summary.
    return (
        "You are running a scheduled TAGO bus arrival alert.\n"
        "- Do not reveal any secrets.\n"
        "- Query TAGO arrivals using the helper script and format a short message.\n\n"
        "Steps:\n"
        f"1) Run: python3 korea-metropolitan-bus-alerts/scripts/tago_bus_alert.py arrivals --city {city} --node {node} --routes {routes_csv}\n"
        "2) Parse the JSON and produce a human-friendly summary (Korean).\n"
        "3) Output ONLY the final message text (no code blocks).\n\n"
        "Format example:\n"
        "[버스 알림]\n"
        "- 535: 3분(2정거장 전) / 다음 12분\n"
        "- 730: 5분 / 다음 18분\n"
    )


def cmd_build_job(args: argparse.Namespace) -> int:
    hh, mm = parse_time(args.time)
    spec = ScheduleSpec(kind=args.schedule, hh=hh, mm=mm, tz=args.tz)
    routes = parse_routes(args.routes)

    job = {
        "name": args.name,
        "schedule": {"kind": "cron", "cron": spec.to_cron(), "tz": spec.tz},
        "sessionTarget": "isolated",
        "payload": {
            "kind": "agentTurn",
            "message": build_prompt(args.city, args.node, routes),
            # deliver target should be set by the registering agent (DM-only)
            "deliver": True,
            "bestEffortDeliver": True,
        },
    }

    print(json.dumps(job, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build-job")
    b.add_argument("--name", required=True)
    b.add_argument("--schedule", choices=["daily", "weekday", "weekend"], required=True)
    b.add_argument("--time", required=True, help="HH:MM")
    b.add_argument("--tz", default="Asia/Seoul")
    b.add_argument("--city", required=True, help="TAGO cityCode")
    b.add_argument("--node", required=True, help="TAGO nodeId")
    b.add_argument("--routes", required=True, help="comma-separated route numbers")
    b.set_defaults(fn=cmd_build_job)

    args = p.parse_args()
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/example.py

```python
#!/usr/bin/env python3
"""bus_alerts.py (skeleton)

Personal repo to track development of the ClawdHub skill package.

Rules:
- DO NOT commit API keys/tokens/passwords.
- This script is a placeholder; implement API calls + cron workflows next.
"""


def main():
    print("korea-metropolitan-bus-alerts: TODO implement TAGO lookup + cron rule creation")


if __name__ == "__main__":
    main()
```

### scripts/rule_wizard.py

```python
#!/usr/bin/env python3
"""rule_wizard.py

Interactive helper to create/manage TAGO bus alert cron jobs.

Goals (MVP):
- Provide a *"skill-like"* interactive CLI to register an alert rule.
- Resolve stop candidates via GPS nearby lookup.
- Generate a Clawdbot cron job JSON and optionally register it via `clawdbot cron add`.

Requirements:
- Python 3
- Env: TAGO_SERVICE_KEY (for stop/arrival queries)
- `clawdbot` CLI available on PATH (only if you choose to register jobs from this wizard)

Security:
- Never prints or stores TAGO_SERVICE_KEY.
- Writes no secrets to repo.

Notes:
- DM-only delivery is enforced by asking for (channel,to) explicitly.
- For Telegram DM, `to` is the numeric chat id (e.g. "8203532117").

Usage:
  python3 rule_wizard.py register
  python3 rule_wizard.py list
  python3 rule_wizard.py remove --job <jobId>
  python3 rule_wizard.py test --city <cityCode> --node <nodeId> --routes 535,730
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from dataclasses import asdict
from typing import Any, Dict, List, Optional, Tuple

from cron_builder import build_prompt, parse_routes, parse_time, ScheduleSpec
from tago_api import arrivals_for_stop, city_codes, format_arrival, stops_by_name, stops_nearby


def _confirm(prompt: str) -> bool:
    ans = input(f"{prompt} (y/N): ").strip().lower()
    return ans in ("y", "yes")


def _pick_one(items: List[str], prompt: str = "Choose") -> int:
    while True:
        raw = input(f"{prompt} [1-{len(items)}]: ").strip()
        try:
            i = int(raw)
        except Exception:
            print("Enter a number.")
            continue
        if 1 <= i <= len(items):
            return i - 1
        print("Out of range.")


def _require_clawdbot() -> str:
    exe = shutil.which("clawdbot")
    if not exe:
        raise RuntimeError("'clawdbot' CLI not found in PATH.")
    return exe


def _run(cmd: List[str]) -> str:
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"Command failed ({p.returncode}): {' '.join(cmd)}\n{p.stderr.strip()}")
    return p.stdout


def cmd_test(args: argparse.Namespace) -> int:
    routes = parse_routes(args.routes)
    arrs = arrivals_for_stop(args.city, args.node)
    arrs = [a for a in arrs if a.route_no in set(routes)]

    if not arrs:
        print("No arrivals found for selected routes.")
        return 0

    grouped: Dict[str, List[Any]] = {}
    for a in arrs:
        grouped.setdefault(a.route_no, []).append(a)

    print("[버스 알림 테스트]")
    for route_no, xs in sorted(grouped.items()):
        nxt = " / ".join(format_arrival(x) for x in xs[:2])
        print(f"- {route_no}: {nxt}")
    return 0


def _interactive_resolve_stop() -> Tuple[str, str, str]:
    print("Stop resolution")
    mode = input("- mode [name|gps] (default name): ").strip().lower() or "name"

    if mode == "gps":
        lat = float(input("- latitude (e.g. 37.5665): ").strip())
        lon = float(input("- longitude (e.g. 126.9780): ").strip())
        cands = stops_nearby(lat, lon, num_rows=30)
        if not cands:
            raise RuntimeError("No stop candidates returned. Try mode=name.")
    else:
        # Name search (MVP): cityCode + keyword
        city = input("- cityCode (enter '?' to search): ").strip()
        if city == "?":
            cq = input("  city name contains (e.g. 인천/고양/서울): ").strip()
            cc = city_codes()
            if cq:
                cc = [c for c in cc if cq in c.city_name]
            if not cc:
                raise RuntimeError("No city codes matched.")
            print("\nCity codes:")
            for i, c in enumerate(cc[:30], start=1):
                print(f"{i:>2}. {c.city_name} ({c.city_code})")
            pick = _pick_one([f"{c.city_name} ({c.city_code})" for c in cc[:30]], prompt="Select city")
            city = cc[pick].city_code
            print(f"Selected cityCode={city}")

        if not city:
            raise RuntimeError("cityCode is required for name search")

        q = input("- stop name keyword (e.g. 한빛초등학교): ").strip()
        if not q:
            raise RuntimeError("keyword is required")

        cands = stops_by_name(city, q, max_results=40)
        if not cands:
            raise RuntimeError("No stop candidates returned for that keyword/cityCode.")

    labels = []
    for s in cands:
        loc = ""
        if s.gps_lat is not None and s.gps_long is not None:
            loc = f" ({s.gps_lat:.5f},{s.gps_long:.5f})"
        labels.append(f"{s.name} | cityCode={s.city_code} nodeId={s.node_id}{loc}")

    print("\nCandidates:")
    for idx, line in enumerate(labels, start=1):
        print(f"{idx:>2}. {line}")

    pick = _pick_one(labels, prompt="Select the correct stop/direction")
    s = cands[pick]
    return s.city_code, s.node_id, s.name


def cmd_register(args: argparse.Namespace) -> int:
    print("\n=== TAGO Bus Alerts: register ===\n")

    schedule = input("Schedule kind [daily|weekday|weekend]: ").strip().lower()
    if schedule not in ("daily", "weekday", "weekend"):
        raise RuntimeError("invalid schedule kind")

    hh, mm = parse_time(input("Time (HH:MM): ").strip())
    routes = parse_routes(input("Routes (comma-separated, e.g. 535,730): ").strip())

    city, node, stop_name = _interactive_resolve_stop()

    name = input(f"Job name (default: {schedule} {hh:02d}:{mm:02d} {stop_name} {'/'.join(routes)}): ").strip()
    if not name:
        name = f"{schedule} {hh:02d}:{mm:02d} {stop_name} {'/'.join(routes)}"

    tz = input("Timezone (default Asia/Seoul): ").strip() or "Asia/Seoul"

    # Delivery target
    channel = input("Deliver channel (e.g. telegram): ").strip() or "telegram"
    to = input("Deliver to (DM chat id / user id target): ").strip()
    if not to:
        raise RuntimeError("delivery target 'to' is required for DM-only")

    spec = ScheduleSpec(kind=schedule, hh=hh, mm=mm, tz=tz)
    job = {
        "name": name,
        "schedule": {"kind": "cron", "cron": spec.to_cron(), "tz": spec.tz},
        "sessionTarget": "isolated",
        "payload": {
            "kind": "agentTurn",
            "message": build_prompt(city, node, routes),
            "deliver": True,
            "bestEffortDeliver": True,
            "channel": channel,
            "to": to,
        },
    }

    print("\n--- job JSON ---")
    print(json.dumps(job, ensure_ascii=False, indent=2))

    if args.no_add:
        print("\n(no-add) Not registering job. Copy the JSON and add via clawdbot cron.")
        return 0

    if not _confirm("Register this job now via 'clawdbot cron add'? "):
        print("Cancelled.")
        return 0

    exe = _require_clawdbot()

    # Use CLI flags rather than raw JSON to minimize risk; this mirrors cron_builder semantics.
    # NOTE: We do not pass secrets.
    cmd = [
        exe,
        "cron",
        "add",
        "--name",
        name,
        "--cron",
        spec.to_cron(),
        "--tz",
        spec.tz,
        "--session",
        "isolated",
        "--message",
        job["payload"]["message"],
        "--deliver",
        "--channel",
        channel,
        "--to",
        to,
    ]

    out = _run(cmd)
    print("\n--- clawdbot output ---")
    print(out.strip())
    return 0


def cmd_list(_: argparse.Namespace) -> int:
    exe = _require_clawdbot()
    out = _run([exe, "cron", "list"])
    print(out.strip())
    return 0


def cmd_remove(args: argparse.Namespace) -> int:
    exe = _require_clawdbot()
    job_id = args.job
    if not _confirm(f"Delete cron job {job_id}?"):
        print("Cancelled.")
        return 0
    out = _run([exe, "cron", "remove", job_id])
    print(out.strip())
    return 0


def main() -> int:
    p = argparse.ArgumentParser(prog="korea-metropolitan-bus-alerts-wizard")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("register", help="Interactive rule registration")
    r.add_argument("--no-add", action="store_true", help="Only print JSON; do not call clawdbot")
    r.set_defaults(fn=cmd_register)

    l = sub.add_parser("list", help="List cron jobs")
    l.set_defaults(fn=cmd_list)

    rm = sub.add_parser("remove", help="Remove a cron job")
    rm.add_argument("--job", required=True)
    rm.set_defaults(fn=cmd_remove)

    t = sub.add_parser("test", help="One-off arrival test (no cron)")
    t.add_argument("--city", required=True)
    t.add_argument("--node", required=True)
    t.add_argument("--routes", required=True)
    t.set_defaults(fn=cmd_test)

    args = p.parse_args()
    try:
        return int(args.fn(args))
    except KeyboardInterrupt:
        print("\nInterrupted.")
        return 130
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/set_tago_key.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Interactive secret setter for TAGO_SERVICE_KEY.
#
# Usage:
#   ./set_tago_key.sh                 # writes ~/.clawdbot/secrets/tago.env
#   ./set_tago_key.sh /path/to/file   # writes given file
#
# It writes a simple env file:
#   TAGO_SERVICE_KEY=...
# with chmod 600.

ENV_FILE="${1:-$HOME/.clawdbot/secrets/tago.env}"
KEY_NAME="TAGO_SERVICE_KEY"

mkdir -p "$(dirname "$ENV_FILE")"

read -r -s -p "${KEY_NAME}: " KEY_VALUE
printf "\n"

if [[ -z "${KEY_VALUE}" ]]; then
  echo "Error: empty key" >&2
  exit 2
fi

TMP_FILE="${ENV_FILE}.tmp"
if [[ -f "$ENV_FILE" ]]; then
  grep -v "^${KEY_NAME}=" "$ENV_FILE" > "$TMP_FILE" || true
else
  : > "$TMP_FILE"
fi

echo "${KEY_NAME}=${KEY_VALUE}" >> "$TMP_FILE"

mv "$TMP_FILE" "$ENV_FILE"
chmod 600 "$ENV_FILE"
unset KEY_VALUE

echo "Saved ${KEY_NAME} to: ${ENV_FILE} (chmod 600)"
echo "Next steps:"
echo "- For one-off testing:  source ${ENV_FILE}"
echo "- For cron jobs (Gateway): add EnvironmentFile=${ENV_FILE} to your systemd user service override, then restart gateway."
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""setup.py — one-command setup for TAGO Bus Alerts

Interactive setup to make TAGO_SERVICE_KEY available to:
- your current shell (optional)
- Clawdbot Gateway systemd user service (so cron jobs can use TAGO)

Features:
- Auto-detect the Gateway systemd unit (supports custom names)
- Prompt for TAGO_SERVICE_KEY (hidden input)
- Save to an env file (default: ~/.clawdbot/secrets/tago.env, chmod 600)
- Write/patch a systemd override EnvironmentFile=...
- Restart the Gateway service
- Smoke-test TAGO API call

No secrets are printed.
"""

from __future__ import annotations

import argparse
import getpass
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import List, Optional


DEFAULT_ENV_FILE = Path.home() / ".clawdbot" / "secrets" / "tago.env"


def run(cmd: List[str], *, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=check)


def list_gateway_units() -> List[str]:
    # List *all* services to include inactive ones
    p = run(["systemctl", "--user", "list-units", "--type=service", "--all", "--no-legend", "--no-pager"], check=True)
    units: List[str] = []
    for line in p.stdout.splitlines():
        # format: UNIT LOAD ACTIVE SUB DESCRIPTION
        parts = line.split(None, 1)
        if not parts:
            continue
        unit = parts[0].strip()
        u = unit.lower()
        if "gateway" in u and "clawdbot" in u and unit.endswith(".service"):
            units.append(unit)
    # Prefer the canonical name
    units_sorted = sorted(units)
    if "clawdbot-gateway.service" in units_sorted:
        units_sorted.remove("clawdbot-gateway.service")
        units_sorted.insert(0, "clawdbot-gateway.service")
    return units_sorted


def choose_unit(candidates: List[str]) -> str:
    if not candidates:
        raise RuntimeError(
            "No systemd user service matching '*clawdbot*gateway*.service' was found. "
            "Are you running the Gateway via systemd --user?"
        )
    if len(candidates) == 1:
        return candidates[0]

    print("Multiple Gateway service units found. Choose one:")
    for i, u in enumerate(candidates, start=1):
        print(f"  {i}. {u}")

    while True:
        raw = input(f"Select [1-{len(candidates)}]: ").strip()
        try:
            idx = int(raw)
        except Exception:
            continue
        if 1 <= idx <= len(candidates):
            return candidates[idx - 1]


def write_env_file(path: Path, key: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")

    # Preserve other lines if file exists, but replace TAGO_SERVICE_KEY line.
    lines: List[str] = []
    if path.exists():
        existing = path.read_text(encoding="utf-8", errors="replace").splitlines(True)
        for ln in existing:
            if ln.startswith("TAGO_SERVICE_KEY="):
                continue
            lines.append(ln)

    lines.append(f"TAGO_SERVICE_KEY={key}\n")
    tmp.write_text("".join(lines), encoding="utf-8")
    os.replace(tmp, path)
    os.chmod(path, 0o600)


def systemd_override_path(unit: str) -> Path:
    # ~/.config/systemd/user/<unit>.d/override.conf
    return Path.home() / ".config" / "systemd" / "user" / f"{unit}.d" / "override.conf"


def patch_override(unit: str, env_file: Path) -> None:
    override = systemd_override_path(unit)
    override.parent.mkdir(parents=True, exist_ok=True)

    content = "[Service]\n" + f"EnvironmentFile=%h/.clawdbot/secrets/{env_file.name}\n"

    # If override exists, keep it simple: replace any previous EnvironmentFile line for our tago file.
    if override.exists():
        old = override.read_text(encoding="utf-8", errors="replace").splitlines(True)
        new_lines: List[str] = []
        in_service = False
        env_written = False
        for ln in old:
            if ln.strip().startswith("["):
                in_service = ln.strip().lower() == "[service]"
            if in_service and ln.strip().startswith("EnvironmentFile=") and "tago.env" in ln:
                # drop old tago env reference
                continue
            new_lines.append(ln)
        # Ensure we have a [Service] block and our EnvironmentFile
        text = "".join(new_lines)
        if "[Service]" not in text and "[service]" not in text.lower():
            text = text.rstrip() + "\n\n[Service]\n"
        if f"EnvironmentFile=%h/.clawdbot/secrets/{env_file.name}" not in text:
            text = text.rstrip() + f"\nEnvironmentFile=%h/.clawdbot/secrets/{env_file.name}\n"
        override.write_text(text, encoding="utf-8")
    else:
        override.write_text(content, encoding="utf-8")


def restart_gateway(unit: str) -> None:
    run(["systemctl", "--user", "daemon-reload"], check=True)
    run(["systemctl", "--user", "restart", unit], check=True)


def smoke_test(repo_root: Path) -> None:
    # A minimal smoke test; uses current environment with TAGO_SERVICE_KEY set.
    script = repo_root / "korea-metropolitan-bus-alerts" / "scripts" / "tago_bus_alert.py"
    if not script.exists():
        return

    p = subprocess.run(
        [sys.executable, str(script), "nearby-stops", "--lat", "37.5665", "--long", "126.9780"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if p.returncode != 0:
        raise RuntimeError(f"Smoke test failed: {p.stderr.strip()}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--env-file", default=str(DEFAULT_ENV_FILE), help="Where to store the env file")
    ap.add_argument("--unit", default=None, help="Override auto-detected gateway unit")
    ap.add_argument(
        "--skip-smoke",
        action="store_true",
        help="Skip the TAGO API smoke test (useful if your network blocks the endpoint).",
    )
    args = ap.parse_args()

    env_file = Path(args.env_file).expanduser()

    # unit detection
    unit = args.unit
    if not unit:
        unit = choose_unit(list_gateway_units())

    print(f"Gateway unit: {unit}")
    print(f"Env file: {env_file}")

    key = getpass.getpass("TAGO_SERVICE_KEY (input hidden): ").strip()
    if not key:
        print("ERROR: empty key", file=sys.stderr)
        return 2

    write_env_file(env_file, key)

    # Put into this process env so smoke test can run
    os.environ["TAGO_SERVICE_KEY"] = key

    patch_override(unit, env_file)
    restart_gateway(unit)

    # Smoke test (TAGO connectivity)
    if not args.skip_smoke:
        repo_root = Path(__file__).resolve().parents[2]
        try:
            smoke_test(repo_root)
        except Exception as e:
            msg = str(e)
            # Most common: serviceKey encoding mismatch (double-encoded) or key not authorized.
            if "403" in msg:
                print(
                    "\nWARNING: TAGO smoke test got HTTP 403 (Forbidden).\n"
                    "This usually means one of:\n"
                    "- serviceKey encoding mismatch (data.go.kr provides both 'Encoding' and 'Decoding' keys)\n"
                    "- the key is not authorized for this API yet\n\n"
                    "Next steps:\n"
                    "1) Try running the test manually after setup:\n"
                    "   python3 korea-metropolitan-bus-alerts/scripts/tago_bus_alert.py nearby-stops --lat 37.5665 --long 126.9780\n"
                    "2) If it still 403s, re-run setup.py and paste the *other* form of the key (Encoding vs Decoding).\n"
                    "   (We now handle already-encoded keys better, but some keys/API permissions still cause 403.)\n"
                    "3) Or rerun with --skip-smoke to complete setup without testing.\n"
                )
                # Do not fail the whole setup on 403; env + systemd wiring may still be correct.
            else:
                raise

    print("\nSetup complete.")
    print("- TAGO key saved (chmod 600)")
    print("- Gateway service override written (EnvironmentFile)")
    print("- Gateway restarted")
    print("\nNext:")
    print("  python3 korea-metropolitan-bus-alerts/scripts/rule_wizard.py register")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/tago_api.py

```python
#!/usr/bin/env python3
"""TAGO API helpers (no secrets)

This module provides small, deterministic helpers to call TAGO OpenAPI endpoints.

Security:
- Never hardcode or print the raw service key.
- Read key from environment variable only.

Env:
- TAGO_SERVICE_KEY (required)

Refs:
- Stop info dataset: https://www.data.go.kr/data/15098534/openapi.do
- Arrival dataset: https://www.data.go.kr/data/15098530/openapi.do
"""

from __future__ import annotations

import os
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple


# data.go.kr endpoints (use HTTPS)
STOP_BASE = "https://apis.data.go.kr/1613000/BusSttnInfoInqireService"
ARRIVAL_BASE = "https://apis.data.go.kr/1613000/ArvlInfoInqireService"


class TagoError(RuntimeError):
    pass


def _get_key() -> str:
    key = os.getenv("TAGO_SERVICE_KEY") or os.getenv("DATA_GO_KR_SERVICE_KEY")
    if not key:
        raise TagoError(
            "Missing TAGO service key. Set TAGO_SERVICE_KEY (or DATA_GO_KR_SERVICE_KEY) in your environment."
        )
    return key


def _http_get_json(url: str, timeout_sec: int = 10) -> Dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": "korea-metropolitan-bus-alerts/0.1"})
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        data = resp.read()
    # TAGO JSON responses are typically UTF-8
    text = data.decode("utf-8", errors="replace")

    import json

    try:
        return json.loads(text)
    except Exception as e:
        raise TagoError(f"Failed to parse JSON response: {e}")


def _build_url(base: str, path: str, params: Dict[str, Any]) -> str:
    """Build request URL.

    data.go.kr service keys are tricky:
    - They often provide an *already URL-encoded* key (contains '%2B', '%2F', ...).
    - If we urlencode() that again, the '%' becomes '%25' and the server may return 403.

    Strategy:
    - If serviceKey contains '%', treat it as already-encoded and do NOT encode it again.
    - Otherwise, normal percent-encode.
    """

    q = {k: v for k, v in params.items() if v is not None}

    parts: List[str] = []
    for k, v in q.items():
        if k == "serviceKey":
            sv = str(v)
            if "%" in sv:
                parts.append(f"serviceKey={sv}")
            else:
                parts.append(f"serviceKey={urllib.parse.quote(sv, safe='')}")
            continue

        if isinstance(v, (list, tuple)):
            for vv in v:
                parts.append(f"{urllib.parse.quote(str(k), safe='')}={urllib.parse.quote(str(vv), safe='')}")
        else:
            parts.append(f"{urllib.parse.quote(str(k), safe='')}={urllib.parse.quote(str(v), safe='')}")

    return f"{base}{path}?{'&'.join(parts)}"


@dataclass
class StopCandidate:
    node_id: str
    city_code: str
    name: str
    gps_lat: Optional[float] = None
    gps_long: Optional[float] = None


@dataclass
class CityCode:
    city_code: str
    city_name: str


def city_codes(*, max_results: int = 500) -> List[CityCode]:
    """List available city codes via getCtyCodeList."""
    key = _get_key()
    url = _build_url(
        STOP_BASE,
        "/getCtyCodeList",
        {
            "serviceKey": key,
            "_type": "json",
            "pageNo": 1,
            "numOfRows": max_results,
        },
    )
    payload = _http_get_json(url)

    items_container = payload.get("response", {}).get("body", {}).get("items", None)
    if not items_container or not isinstance(items_container, dict):
        items = []
    else:
        items = items_container.get("item", [])
        if isinstance(items, dict):
            items = [items]

    out: List[CityCode] = []
    for it in items:
        code = str(it.get("citycode") or "").strip()
        name = str(it.get("cityname") or it.get("citynm") or "").strip()
        if not code or not name:
            continue
        out.append(CityCode(city_code=code, city_name=name))
        if len(out) >= max_results:
            break

    return out


def stops_nearby(gps_lat: float, gps_long: float, *, num_rows: int = 30) -> List[StopCandidate]:
    """Return nearby stop candidates (within ~500m) by GPS.

    NOTE: This uses getCrdntPrxmtSttnList.
    If this returns zero candidates (some regions/keys), fall back to name search.
    """
    key = _get_key()
    url = _build_url(
        STOP_BASE,
        "/getCrdntPrxmtSttnList",
        {
            "serviceKey": key,
            "_type": "json",
            "pageNo": 1,
            "numOfRows": num_rows,
            "gpsLati": gps_lat,
            "gpsLong": gps_long,
        },
    )
    payload = _http_get_json(url)

    # TAGO sometimes returns body.items as an empty string when no results.
    items_container = payload.get("response", {}).get("body", {}).get("items", None)
    if not items_container or not isinstance(items_container, dict):
        items = []
    else:
        items = items_container.get("item", [])
        if isinstance(items, dict):
            items = [items]

    out: List[StopCandidate] = []
    for it in items:
        node_id = str(it.get("nodeid") or "").strip()
        city_code = str(it.get("citycode") or "").strip()
        name = str(it.get("nodenm") or "").strip()
        if not node_id or not city_code or not name:
            continue
        out.append(
            StopCandidate(
                node_id=node_id,
                city_code=city_code,
                name=name,
                gps_lat=_safe_float(it.get("gpslati")),
                gps_long=_safe_float(it.get("gpslong")),
            )
        )
    return out


def stops_by_name(
    city_code: str,
    keyword: str = "",
    *,
    max_results: int = 40,
    page_size: int = 100,
    max_pages: int = 3,
) -> List[StopCandidate]:
    """Search stops by name within a city.

    Uses getSttnNoList. In practice this endpoint often requires `cityCode` and may
    optionally support a name filter parameter depending on backend.

    Strategy:
    - Request pages from getSttnNoList
    - Filter locally by `keyword` (substring match)

    This is a pragmatic MVP approach; it may be slower for big cities.
    """
    key = _get_key()
    keyword = (keyword or "").strip()

    out: List[StopCandidate] = []
    seen = set()

    for page_no in range(1, max_pages + 1):
        url = _build_url(
            STOP_BASE,
            "/getSttnNoList",
            {
                "serviceKey": key,
                "_type": "json",
                "pageNo": page_no,
                "numOfRows": page_size,
                "cityCode": city_code,
                # Some deployments accept a name filter; keep it best-effort.
                "nodeNm": keyword if keyword else None,
            },
        )
        payload = _http_get_json(url)

        items_container = payload.get("response", {}).get("body", {}).get("items", None)
        if not items_container or not isinstance(items_container, dict):
            items = []
        else:
            items = items_container.get("item", [])
            if isinstance(items, dict):
                items = [items]

        if not items:
            break

        for it in items:
            node_id = str(it.get("nodeid") or "").strip()
            name = str(it.get("nodenm") or "").strip()
            cc = str(it.get("citycode") or city_code).strip()
            if not node_id or not name:
                continue
            if keyword and keyword not in name:
                continue
            k = (cc, node_id)
            if k in seen:
                continue
            seen.add(k)
            out.append(
                StopCandidate(
                    node_id=node_id,
                    city_code=cc,
                    name=name,
                    gps_lat=_safe_float(it.get("gpslati")),
                    gps_long=_safe_float(it.get("gpslong")),
                )
            )
            if len(out) >= max_results:
                return out

    return out


def _safe_float(x: Any) -> Optional[float]:
    try:
        if x is None:
            return None
        return float(x)
    except Exception:
        return None


@dataclass
class Arrival:
    route_no: str
    arr_time_sec: int
    arr_prev_station_cnt: Optional[int]
    route_id: Optional[str] = None
    vehicle_type: Optional[str] = None


def arrivals_for_stop(city_code: str, node_id: str, *, num_rows: int = 200) -> List[Arrival]:
    """Return arrival list for a stop (dataset 15098530)."""
    key = _get_key()
    url = _build_url(
        ARRIVAL_BASE,
        "/getSttnAcctoArvlPrearngeInfoList",
        {
            "serviceKey": key,
            "_type": "json",
            "pageNo": 1,
            "numOfRows": num_rows,
            "cityCode": city_code,
            "nodeId": node_id,
        },
    )
    payload = _http_get_json(url)

    items_container = payload.get("response", {}).get("body", {}).get("items", None)
    if not items_container or not isinstance(items_container, dict):
        items = []
    else:
        items = items_container.get("item", [])
        if isinstance(items, dict):
            items = [items]

    out: List[Arrival] = []
    for it in items:
        route_no = str(it.get("routeno") or "").strip()
        arr_time = it.get("arrtime")
        prev_cnt = it.get("arrprevstationcnt")
        if not route_no or arr_time is None:
            continue
        try:
            arr_time_sec = int(arr_time)
        except Exception:
            continue
        try:
            prev_i = int(prev_cnt) if prev_cnt is not None else None
        except Exception:
            prev_i = None
        out.append(
            Arrival(
                route_no=route_no,
                arr_time_sec=arr_time_sec,
                arr_prev_station_cnt=prev_i,
                route_id=(str(it.get("routeid")).strip() if it.get("routeid") is not None else None),
                vehicle_type=(str(it.get("vehicletp")).strip() if it.get("vehicletp") is not None else None),
            )
        )

    # sort by time
    out.sort(key=lambda a: a.arr_time_sec)
    return out


def format_arrival(arr: Arrival) -> str:
    minutes = max(0, int(round(arr.arr_time_sec / 60)))
    if arr.arr_prev_station_cnt is not None:
        return f"{minutes}분 ({arr.arr_prev_station_cnt}정거장 전)"
    return f"{minutes}분"
```

### scripts/tago_bus_alert.py

```python
#!/usr/bin/env python3
"""korea-metropolitan-bus-alerts MVP CLI helpers.

This script is meant to be used by an agent (Clawdbot) as a deterministic helper.
It does NOT register cron automatically in this repo; the skill guides users
through Clawdbot cron registration.

Commands:
- nearby-stops --lat <float> --long <float>
- arrivals --city <cityCode> --node <nodeId> [--routes 535,730]

Env:
- TAGO_SERVICE_KEY (required)

Security:
- Never print the service key.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from tago_api import arrivals_for_stop, city_codes, format_arrival, stops_by_name, stops_nearby


def cmd_nearby_stops(args: argparse.Namespace) -> int:
    items = stops_nearby(args.lat, args.long, num_rows=args.num_rows)
    out = [
        {
            "nodeId": s.node_id,
            "cityCode": s.city_code,
            "name": s.name,
            "gpsLat": s.gps_lat,
            "gpsLong": s.gps_long,
        }
        for s in items
    ]
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def _parse_routes(s: Optional[str]) -> Optional[List[str]]:
    if not s:
        return None
    parts = [p.strip() for p in s.split(",") if p.strip()]
    return parts or None


def _cmd_city_codes(args: argparse.Namespace) -> int:
    items = city_codes()
    q = (args.q or "").strip()
    if q:
        items = [c for c in items if q in c.city_name]
    out = [{"cityCode": c.city_code, "cityName": c.city_name} for c in items]
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def _cmd_search_stops(args: argparse.Namespace) -> int:
    items = stops_by_name(args.city, args.q, max_results=args.max)
    out = [
        {
            "nodeId": s.node_id,
            "cityCode": s.city_code,
            "name": s.name,
            "gpsLat": s.gps_lat,
            "gpsLong": s.gps_long,
        }
        for s in items
    ]
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_arrivals(args: argparse.Namespace) -> int:
    routes = _parse_routes(args.routes)
    arrs = arrivals_for_stop(args.city, args.node, num_rows=args.num_rows)
    if routes:
        wanted = set(routes)
        arrs = [a for a in arrs if a.route_no in wanted]

    # group by route
    grouped = {}
    for a in arrs:
        grouped.setdefault(a.route_no, []).append(a)

    # output a compact structure
    out = []
    for route_no, xs in sorted(grouped.items(), key=lambda kv: kv[0]):
        out.append(
            {
                "routeNo": route_no,
                "next": [format_arrival(x) for x in xs[:2]],
            }
        )

    print(json.dumps({"cityCode": args.city, "nodeId": args.node, "arrivals": out}, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    p = argparse.ArgumentParser(prog="korea-metropolitan-bus-alerts")
    sub = p.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("nearby-stops", help="List nearby stop candidates by GPS")
    p1.add_argument("--lat", type=float, required=True)
    p1.add_argument("--long", type=float, required=True)
    p1.add_argument("--num-rows", type=int, default=30)
    p1.set_defaults(fn=cmd_nearby_stops)

    p_city = sub.add_parser("city-codes", help="List TAGO city codes")
    p_city.add_argument("--q", help="Optional substring filter for city name")
    p_city.set_defaults(fn=lambda a: _cmd_city_codes(a))

    p_name = sub.add_parser("search-stops", help="Search stops by name within a cityCode")
    p_name.add_argument("--city", required=True, help="TAGO cityCode")
    p_name.add_argument("--q", required=True, help="Stop name keyword")
    p_name.add_argument("--max", type=int, default=40)
    p_name.set_defaults(fn=lambda a: _cmd_search_stops(a))

    p2 = sub.add_parser("arrivals", help="List arrivals for a stop (optionally filtered by route numbers)")
    p2.add_argument("--city", required=True, help="TAGO cityCode")
    p2.add_argument("--node", required=True, help="TAGO nodeId")
    p2.add_argument("--routes", help="Comma-separated route numbers to filter")
    p2.add_argument("--num-rows", type=int, default=200)
    p2.set_defaults(fn=cmd_arrivals)

    args = p.parse_args()
    try:
        # Some parsers use a lambda, ensure call semantics.
        fn = getattr(args, "fn", None)
        if fn is None:
            raise RuntimeError("no command handler")
        return int(fn(args))
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

