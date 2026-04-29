---
name: beaconchain
description: Monitor Ethereum validator dashboard health on beaconcha.in via V2 API, focused on one-check-per-day status and BeaconScore-first triage. Use when the user asks to check validator health, BeaconScore, missed duties, or set up low-anxiety daily monitoring/alerts for a beaconcha.in dashboard.
metadata:
  {
    "openclaw":
      {
        "requires":
          {
            "bins": ["python3"],
            "env": ["BEACONCHAIN_API_KEY", "BEACONCHAIN_DASHBOARD_ID"],
          },
        "disableModelInvocation": true,
      },
  }
---

# Beaconchain

Use this skill to reduce validator-check anxiety: do one concise daily health check, then only surface issues.

## Quick Start

1. Set credentials as env vars:
   - `BEACONCHAIN_API_KEY`
   - `BEACONCHAIN_DASHBOARD_ID`
2. Run:

```bash
python3 skills/beaconchain/scripts/check_dashboard.py --json
```

3. Interpret exit code:
   - `0` = good
   - `2` = bad (needs attention)
   - `1` = error (auth/rate-limit/endpoint failure)

## Monitoring Workflow

1. Run `scripts/check_dashboard.py` once per day.
2. If `status=good`, respond with a short reassurance and avoid extra detail.
3. If `status=bad`, report:
   - BeaconScore (if available)
   - Which signal tripped (missed/penalty fallback)
   - Next action: inspect dashboard details and validator logs.
4. If `status=error`, report key checks:
   - API key validity
   - dashboard ID
   - plan/rate-limit permissions.

## Command Patterns

### Basic check

```bash
python3 skills/beaconchain/scripts/check_dashboard.py
```

### JSON output (for cron/parsing)

```bash
python3 skills/beaconchain/scripts/check_dashboard.py --json
```

### Custom threshold

```bash
python3 skills/beaconchain/scripts/check_dashboard.py --warn-threshold 75
```

## Notes

- Script uses `POST /api/v2/ethereum/validators/performance-aggregate` with dashboard selector and reads `data.beaconscore.total` directly.
- Default window is `24h`; supported windows: `24h`, `7d`, `30d`, `90d`, `all_time`.
- Keep responses intentionally terse when healthy to support low-anxiety operations.

## Security & Transparency

- Runtime: `python3` only, using Python standard library (`argparse`, `json`, `urllib`, `datetime`).
- Credentials: reads `BEACONCHAIN_API_KEY` and `BEACONCHAIN_DASHBOARD_ID` (or equivalent CLI flags).
- Network egress: only `https://beaconcha.in/api/v2/ethereum/validators/performance-aggregate`.
- Local filesystem: no writes, no shell execution, no subprocess spawning.

## References

- API overview: `references/api-notes.md`

## [Additional Markdown]

### references/api-notes.md

# Beaconcha.in API Notes (Dashboard Monitoring Foundation)

## Auth

Use header:

`Authorization: Bearer <API_KEY>`

## Dashboard selector pattern (V2)

Most validator analytics endpoints accept:

```json
{
  "chain": "mainnet",
  "validator": { "dashboard_id": 123 }
}
```

Optional:

```json
"range": { "evaluation_window": "24h" }
```

## Endpoints used by this foundation

Primary:
- `POST /api/v2/ethereum/validators/performance-aggregate`

This endpoint directly returns dashboard-level BeaconScore (`data.beaconscore.total`) and duty-miss stats, which makes it ideal for low-anxiety daily checks.

Optional secondary (for deep dives):
- `POST /api/v2/ethereum/validators/performance-list` (per-validator/per-epoch details)

## Why this foundation works

- Keeps API surface area small.
- Supports dashboard-level checks (not per-validator micromanagement).
- Enables one daily “am I good?” status for anxiety reduction.

## Next iteration ideas

- Add dedicated endpoint once BeaconScore field/path is confirmed in your account response.
- Add cron wrapper for daily scheduled checks + issue-only notifications.
- Add group-level checks via `group_id` when needed.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thisisjeron",
  "slug": "beaconchain",
  "displayName": "Beaconchain",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770774552028,
    "commit": "https://github.com/openclaw/skills/commit/9e7f2e393c3677d9c65ec0e2009d62f8b554e201"
  },
  "history": []
}
```

### scripts/check_dashboard.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_URL = "https://beaconcha.in"


def post_json(url: str, api_key: str, payload: dict, timeout: int = 20):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "openclaw-beaconchain-skill/0.3",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(
        description="Check Beaconcha.in dashboard health using BeaconScore from performance-aggregate."
    )
    parser.add_argument("--dashboard-id", default=os.getenv("BEACONCHAIN_DASHBOARD_ID"))
    parser.add_argument("--api-key", default=os.getenv("BEACONCHAIN_API_KEY"))
    parser.add_argument("--chain", default=os.getenv("BEACONCHAIN_CHAIN", "mainnet"))
    parser.add_argument(
        "--window",
        default=os.getenv("BEACONCHAIN_WINDOW", "24h"),
        choices=["24h", "7d", "30d", "90d", "all_time"],
        help="Evaluation window supported by Beaconcha.in performance-aggregate.",
    )
    parser.add_argument(
        "--warn-threshold",
        type=float,
        default=float(os.getenv("BEACONCHAIN_WARN_THRESHOLD", "95")),
        help="BeaconScore threshold (0-100 or 0-1). Default 95%.",
    )
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument("--json", action="store_true", help="Print detailed JSON output")
    args = parser.parse_args()

    if not args.dashboard_id or not args.api_key:
        print("ERROR: Set BEACONCHAIN_DASHBOARD_ID and BEACONCHAIN_API_KEY (or pass --dashboard-id/--api-key).")
        return 1

    threshold = args.warn_threshold / 100.0 if args.warn_threshold > 1 else args.warn_threshold

    result = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "dashboard_id": int(args.dashboard_id),
        "chain": args.chain,
        "window": args.window,
        "epoch": None,
        "beaconscore": {
            "total": None,
            "attestation": None,
            "proposal": None,
            "sync_committee": None,
        },
        "duty_missed": {"attestation": 0, "proposal": 0, "sync_committee": 0},
        "finality": None,
        "status": "unknown",
        "summary": "",
        "errors": [],
    }

    try:
        payload = post_json(
            f"{BASE_URL}/api/v2/ethereum/validators/performance-aggregate",
            args.api_key,
            {
                "chain": args.chain,
                "validator": {"dashboard_id": int(args.dashboard_id)},
                "range": {"evaluation_window": args.window},
            },
            timeout=args.timeout,
        )
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        result["errors"].append({"source": "performance-aggregate", "http_status": e.code, "body": body[:400]})
        result["status"] = "error"
        result["summary"] = "performance-aggregate request failed."
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"status=error summary={result['summary']}")
        return 1
    except Exception as e:
        result["errors"].append({"source": "performance-aggregate", "error": str(e)})
        result["status"] = "error"
        result["summary"] = "performance-aggregate request failed."
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"status=error summary={result['summary']}")
        return 1

    data = payload.get("data") or {}
    bs = data.get("beaconscore") or {}
    duties = data.get("duties") or {}

    for k in ["total", "attestation", "proposal", "sync_committee"]:
        v = bs.get(k)
        if isinstance(v, (int, float)):
            result["beaconscore"][k] = float(v)

    result["duty_missed"]["attestation"] = int(((duties.get("attestation") or {}).get("missed") or 0))
    result["duty_missed"]["proposal"] = int(((duties.get("proposal") or {}).get("missed") or 0))
    result["duty_missed"]["sync_committee"] = int(((duties.get("sync_committee") or {}).get("missed") or 0))

    result["finality"] = data.get("finality")

    try:
        result["epoch"] = int(payload.get("range", {}).get("epoch", {}).get("end"))
    except Exception:
        result["epoch"] = None

    total = result["beaconscore"]["total"]
    if total is not None:
        if total >= threshold:
            result["status"] = "good"
            result["summary"] = f"BeaconScore {total*100:.2f}% (threshold {threshold*100:.2f}%)"
            exit_code = 0
        else:
            result["status"] = "bad"
            result["summary"] = f"BeaconScore {total*100:.2f}% below threshold {threshold*100:.2f}%"
            exit_code = 2
    else:
        missed_total = sum(result["duty_missed"].values())
        if missed_total > 0:
            result["status"] = "bad"
            result["summary"] = f"No BeaconScore total returned; missed duties detected ({missed_total})."
            exit_code = 2
        else:
            result["status"] = "good"
            result["summary"] = "No BeaconScore total returned; no missed duties detected."
            exit_code = 0

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"status={result['status']} summary={result['summary']}")
        if total is not None:
            print(
                "beaconscore="
                f"total:{result['beaconscore']['total']*100:.2f}% "
                f"att:{(result['beaconscore']['attestation']*100 if result['beaconscore']['attestation'] is not None else float('nan')):.2f}% "
                f"prop:{(result['beaconscore']['proposal']*100 if result['beaconscore']['proposal'] is not None else float('nan')):.2f}% "
                f"sync:{(result['beaconscore']['sync_committee']*100 if result['beaconscore']['sync_committee'] is not None else float('nan')):.2f}%"
            )
        print(
            "missed_duties="
            f"att:{result['duty_missed']['attestation']} "
            f"prop:{result['duty_missed']['proposal']} "
            f"sync:{result['duty_missed']['sync_committee']}"
        )
        if result["epoch"] is not None:
            print(f"epoch_end={result['epoch']} finality={result['finality']}")
        if result["errors"]:
            print(f"errors={len(result['errors'])} (use --json for details)")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
```

