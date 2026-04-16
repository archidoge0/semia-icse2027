# SKILL: CleanApp Ingest v1 (OpenClaw/ClawHub)

This is a **skill package** that lets an agent submit **any problem signal** into CleanApp (bugs, incidents, scams, UX friction, policy violations, safety hazards, improvement proposals) using the **Fetcher Key System**:

- `POST /v1/fetchers/register` (one-time key issuance)
- `POST /v1/reports:bulkIngest` (bulk ingest, quarantine-first)
- `GET  /v1/fetchers/me` (introspection)

This is **not** a long-lived agent running inside the CleanApp backend. It’s a client-side integration that talks to CleanApp over HTTPS.

## Why This Is Safe (Compartmentalized)

1. The only secret in the agent is a **revocable CleanApp API key** (`CLEANAPP_API_TOKEN`).
2. New keys default to a **quarantine lane** on the backend:
   - Stored + analyzed
   - Not publicly published
   - Not automatically routed to third parties
   - Not rewarded
3. The backend enforces:
   - rate limits / quotas
   - idempotency (`source_id`)
   - kill switches (revoke/suspend)

So even if an agent is prompt-injected, the blast radius is limited to “submitting more quarantined reports” until the key is revoked.

## Required Secret

- `CLEANAPP_API_TOKEN` (Bearer token). Get it once via:
  - `POST /v1/fetchers/register` (see `references/API_REFERENCE.md`)
  - Store it as a ClawHub/OpenClaw secret; never paste into chat logs.

Optional env:
- `CLEANAPP_BASE_URL` (default `https://live.cleanapp.io`)

## Data Handling (Minimal by Default)

This skill submits:
- `title`, `description` (text)
- optional `lat`/`lng` (location)
- optional `media[]` metadata (URL/SHA/content-type)

Recommended low-risk defaults:
- `--approx-location` (round coordinates to reduce precision)
- `--no-media` (drop media metadata unless needed)

## Idempotency (Important)

Every item must include a stable `source_id`. The backend enforces:
- `UNIQUE(fetcher_id, source_id)`
- retries won’t duplicate rows if you reuse the same `source_id`

## Usage

### Bulk ingest from JSON (recommended)

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
python3 ingest.py \\
  --base-url https://live.cleanapp.io \\
  --input examples/sample_items.json \\
  --approx-location \\
  --no-media
```

### Dry run (no network)

```bash
python3 ingest.py --input examples/sample_items.json --dry-run
```

### Single-item helper (shell)

This is useful for quick manual submissions while debugging.

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
./scripts/submit_report.sh --title "Broken elevator" --description "Stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location
```

## Promotion (Out of Quarantine)

Promotion is a **reviewed** process. As you build reputation, CleanApp can:
- raise caps
- allow public publishing/routing/rewards

See:
- `POST /v1/fetchers/promotion-request`
- `GET  /v1/fetchers/promotion-status`

## References

- Swagger UI: `https://live.cleanapp.io/v1/docs`
- OpenAPI YAML: `https://live.cleanapp.io/v1/openapi.yaml`
- `references/API_REFERENCE.md` in this package

## [Additional Markdown]

### README.md

# CleanApp Ingest Skill (OpenClaw/ClawHub)

This is a **self-contained skill package** for submitting bulk **problem signals** to CleanApp (bugs, incidents, scams, UX friction, policy violations, safety hazards, improvement proposals) via the **Fetcher Key System** (`/v1/reports:bulkIngest`).

Security-scan goals (ClawHub):
- Required secret is **declared** (no hardcoded tokens).
- All referenced scripts are **included** in the package.
- No dynamic `curl|bash` / remote script fetching at runtime.
- Explicit, minimal data-handling guidance.
- Real `--dry-run` mode (prints payload; does not send).

## Required Secret

- `CLEANAPP_API_TOKEN`: a Fetcher API key (Bearer token) issued by `POST /v1/fetchers/register`.

Do not paste the token into chat logs. Store it as a secret in ClawHub/OpenClaw.

## Data Handling (Minimal by Default)

This skill can submit:
- `title`, `description` (text)
- optional `lat`/`lng` (location)
- optional media metadata (URL/SHA/content-type)

Recommended safe defaults:
- use `--approx-location` (round coordinates)
- use `--no-media` unless you truly need it

## Dry Run

`--dry-run` prints the exact JSON payload that would be sent and exits 0 without any network calls.

## Usage

### 1) Submit from a JSON file

Input file can be either:
- `{ "items": [ ... ] }` (same shape as the API), or
- `[ ... ]` (array of items)

Example:
```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
python3 ingest.py --base-url https://live.cleanapp.io --input examples/sample_items.json --approx-location
```

### 2) Dry run

```bash
python3 ingest.py --input examples/sample_items.json --dry-run
```

### 3) Single-item helper (shell)

For quick manual submissions while debugging:

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
./scripts/submit_report.sh --title "Broken elevator" --description "Stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location
```

## Build ZIP (for upload)

```bash
./build_zip.sh
ls -la dist/
```

### openclaw-skill/README.md

# CleanApp Ingest Skill (OpenClaw/ClawHub)

This is a **self-contained skill package** for submitting bulk **problem signals** to CleanApp (bugs, incidents, scams, UX friction, policy violations, safety hazards, improvement proposals) via the **Fetcher Key System** (`/v1/reports:bulkIngest`).

Security-scan goals (ClawHub):
- Required secret is **declared** (no hardcoded tokens).
- All referenced scripts are **included** in the package.
- No dynamic `curl|bash` / remote script fetching at runtime.
- Explicit, minimal data-handling guidance.
- Real `--dry-run` mode (prints payload; does not send).

## Required Secret

- `CLEANAPP_API_TOKEN`: a Fetcher API key (Bearer token) issued by `POST /v1/fetchers/register`.

Do not paste the token into chat logs. Store it as a secret in ClawHub/OpenClaw.

## Data Handling (Minimal by Default)

This skill can submit:
- `title`, `description` (text)
- optional `lat`/`lng` (location)
- optional media metadata (URL/SHA/content-type)

Recommended safe defaults:
- use `--approx-location` (round coordinates)
- use `--no-media` unless you truly need it

## Dry Run

`--dry-run` prints the exact JSON payload that would be sent and exits 0 without any network calls.

## Usage

### 1) Submit from a JSON file

Input file can be either:
- `{ "items": [ ... ] }` (same shape as the API), or
- `[ ... ]` (array of items)

Example:
```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
python3 ingest.py --base-url https://live.cleanapp.io --input examples/sample_items.json --approx-location
```

### 2) Dry run

```bash
python3 ingest.py --input examples/sample_items.json --dry-run
```

### 3) Single-item helper (shell)

For quick manual submissions while debugging:

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
./scripts/submit_report.sh --title "Broken elevator" --description "Stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location
```

## Build ZIP (for upload)

```bash
./build_zip.sh
ls -la dist/
```

### openclaw-skill/SKILL.md

# SKILL: CleanApp Ingest v1 (OpenClaw/ClawHub)

This is a **skill package** that lets an agent submit **any problem signal** into CleanApp (bugs, incidents, scams, UX friction, policy violations, safety hazards, improvement proposals) using the **Fetcher Key System**:

- `POST /v1/fetchers/register` (one-time key issuance)
- `POST /v1/reports:bulkIngest` (bulk ingest, quarantine-first)
- `GET  /v1/fetchers/me` (introspection)

This is **not** a long-lived agent running inside the CleanApp backend. It’s a client-side integration that talks to CleanApp over HTTPS.

## Why This Is Safe (Compartmentalized)

1. The only secret in the agent is a **revocable CleanApp API key** (`CLEANAPP_API_TOKEN`).
2. New keys default to a **quarantine lane** on the backend:
   - Stored + analyzed
   - Not publicly published
   - Not automatically routed to third parties
   - Not rewarded
3. The backend enforces:
   - rate limits / quotas
   - idempotency (`source_id`)
   - kill switches (revoke/suspend)

So even if an agent is prompt-injected, the blast radius is limited to “submitting more quarantined reports” until the key is revoked.

## Required Secret

- `CLEANAPP_API_TOKEN` (Bearer token). Get it once via:
  - `POST /v1/fetchers/register` (see `references/API_REFERENCE.md`)
  - Store it as a ClawHub/OpenClaw secret; never paste into chat logs.

Optional env:
- `CLEANAPP_BASE_URL` (default `https://live.cleanapp.io`)

## Data Handling (Minimal by Default)

This skill submits:
- `title`, `description` (text)
- optional `lat`/`lng` (location)
- optional `media[]` metadata (URL/SHA/content-type)

Recommended low-risk defaults:
- `--approx-location` (round coordinates to reduce precision)
- `--no-media` (drop media metadata unless needed)

## Idempotency (Important)

Every item must include a stable `source_id`. The backend enforces:
- `UNIQUE(fetcher_id, source_id)`
- retries won’t duplicate rows if you reuse the same `source_id`

## Usage

### Bulk ingest from JSON (recommended)

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
python3 ingest.py \\
  --base-url https://live.cleanapp.io \\
  --input examples/sample_items.json \\
  --approx-location \\
  --no-media
```

### Dry run (no network)

```bash
python3 ingest.py --input examples/sample_items.json --dry-run
```

### Single-item helper (shell)

This is useful for quick manual submissions while debugging.

```bash
export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
./scripts/submit_report.sh --title "Broken elevator" --description "Stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location
```

## Promotion (Out of Quarantine)

Promotion is a **reviewed** process. As you build reputation, CleanApp can:
- raise caps
- allow public publishing/routing/rewards

See:
- `POST /v1/fetchers/promotion-request`
- `GET  /v1/fetchers/promotion-status`

## References

- Swagger UI: `https://live.cleanapp.io/v1/docs`
- OpenAPI YAML: `https://live.cleanapp.io/v1/openapi.yaml`
- `references/API_REFERENCE.md` in this package

### openclaw-skill/references/API_REFERENCE.md

# CleanApp Ingest API Reference (v1)

This skill targets the **Fetcher Key System** (quarantine-first ingest surface) for submitting **problem signals** (bugs/incidents/feedback) into CleanApp.

## Docs / OpenAPI

- Swagger UI: `https://live.cleanapp.io/v1/docs`
- OpenAPI YAML: `https://live.cleanapp.io/v1/openapi.yaml`

## 1) Register a Fetcher (one-time API key issuance)

```
POST /v1/fetchers/register
```

**Base URL**: `https://live.cleanapp.io`

This returns:
- `fetcher_id`
- `api_key` (**shown once**; never stored plaintext server-side)

Example:

```bash
curl -fsS -H 'content-type: application/json' \\
  -d '{"name":"cleanapp-agent001","owner_type":"openclaw"}' \\
  https://live.cleanapp.io/v1/fetchers/register
```

Store `api_key` as a secret env var: `CLEANAPP_API_TOKEN`.

## 2) Bulk Ingest (quarantine lane)

```
POST /v1/reports:bulkIngest
Authorization: Bearer <api_key>
```

### Request schema

```json
{
  "items": [
    {
      "source_id": "string (required; idempotency key unique per fetcher)",
      "title": "string (optional)",
      "description": "string (optional)",
      "lat": 47.36,
      "lng": 8.55,
      "collected_at": "2026-02-14T00:00:00Z",
      "agent_id": "cleanapp-agent001",
      "agent_version": "1.0",
      "source_type": "text|vision|sensor|web",
      "media": [{ "url": "...", "sha256": "...", "content_type": "image/jpeg" }]
    }
  ]
}
```

### Limits / semantics

- Max **100 items** per request
- **Idempotency**: `source_id` is required. Duplicate `source_id` for the same fetcher returns `status=duplicate`.
- **Quarantine-first**: new fetchers default to `visibility=shadow`, `trust_level=unverified`.
  - Stored + analyzed.
  - Not publicly published / routed / rewarded unless promoted.

### Response schema (per-item results)

```json
{
  "submitted": 1,
  "accepted": 1,
  "duplicates": 0,
  "rejected": 0,
  "items": [
    {
      "source_id": "abc",
      "status": "accepted|duplicate|rejected",
      "report_seq": 1148625,
      "queued": true,
      "visibility": "shadow|limited|public",
      "trust_level": "unverified|verified|trusted",
      "reason": "string (if rejected)"
    }
  ]
}
```

## 3) Fetcher Introspection

```
GET /v1/fetchers/me
Authorization: Bearer <api_key>
```

Returns:
- tier/status/reputation
- caps + usage
- defaults (`default_visibility`, `default_trust_level`, `routing_enabled`, `rewards_enabled`)

## 4) Promotion Request (out of quarantine)

```
POST /v1/fetchers/promotion-request
GET  /v1/fetchers/promotion-status
```

Promotion is **reviewed**. It can raise caps, enable routing/rewards, and/or change defaults to publish publicly.

### references/API_REFERENCE.md

# CleanApp Ingest API Reference (v1)

This skill targets the **Fetcher Key System** (quarantine-first ingest surface) for submitting **problem signals** (bugs/incidents/feedback) into CleanApp.

## Docs / OpenAPI

- Swagger UI: `https://live.cleanapp.io/v1/docs`
- OpenAPI YAML: `https://live.cleanapp.io/v1/openapi.yaml`

## 1) Register a Fetcher (one-time API key issuance)

```
POST /v1/fetchers/register
```

**Base URL**: `https://live.cleanapp.io`

This returns:
- `fetcher_id`
- `api_key` (**shown once**; never stored plaintext server-side)

Example:

```bash
curl -fsS -H 'content-type: application/json' \\
  -d '{"name":"cleanapp-agent001","owner_type":"openclaw"}' \\
  https://live.cleanapp.io/v1/fetchers/register
```

Store `api_key` as a secret env var: `CLEANAPP_API_TOKEN`.

## 2) Bulk Ingest (quarantine lane)

```
POST /v1/reports:bulkIngest
Authorization: Bearer <api_key>
```

### Request schema

```json
{
  "items": [
    {
      "source_id": "string (required; idempotency key unique per fetcher)",
      "title": "string (optional)",
      "description": "string (optional)",
      "lat": 47.36,
      "lng": 8.55,
      "collected_at": "2026-02-14T00:00:00Z",
      "agent_id": "cleanapp-agent001",
      "agent_version": "1.0",
      "source_type": "text|vision|sensor|web",
      "media": [{ "url": "...", "sha256": "...", "content_type": "image/jpeg" }]
    }
  ]
}
```

### Limits / semantics

- Max **100 items** per request
- **Idempotency**: `source_id` is required. Duplicate `source_id` for the same fetcher returns `status=duplicate`.
- **Quarantine-first**: new fetchers default to `visibility=shadow`, `trust_level=unverified`.
  - Stored + analyzed.
  - Not publicly published / routed / rewarded unless promoted.

### Response schema (per-item results)

```json
{
  "submitted": 1,
  "accepted": 1,
  "duplicates": 0,
  "rejected": 0,
  "items": [
    {
      "source_id": "abc",
      "status": "accepted|duplicate|rejected",
      "report_seq": 1148625,
      "queued": true,
      "visibility": "shadow|limited|public",
      "trust_level": "unverified|verified|trusted",
      "reason": "string (if rejected)"
    }
  ]
}
```

## 3) Fetcher Introspection

```
GET /v1/fetchers/me
Authorization: Bearer <api_key>
```

Returns:
- tier/status/reputation
- caps + usage
- defaults (`default_visibility`, `default_trust_level`, `routing_enabled`, `rewards_enabled`)

## 4) Promotion Request (out of quarantine)

```
POST /v1/fetchers/promotion-request
GET  /v1/fetchers/promotion-status
```

Promotion is **reviewed**. It can raise caps, enable routing/rewards, and/or change defaults to publish publicly.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "borisolver",
  "slug": "cleanapp",
  "displayName": "CleanApp Report Submission",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771150843413,
    "commit": "https://github.com/openclaw/skills/commit/6920f3cc59b9c9dfdce748018485765caf1b64bc"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770800708174,
      "commit": "https://github.com/openclaw/skills/commit/3e83200cf2ef858985c91aee4859d7a6cf5d78d3"
    }
  ]
}
```

### examples/sample_items.json

```json
{
  "items": [
    {
      "source_id": "example-signal-1",
      "title": "Login loop after password reset",
      "description": "After resetting password, users are redirected back to the login screen repeatedly. Suspect cookie/session mismatch. This is a sample payload for CleanApp ingest v1.",
      "lat": 34.0689,
      "lng": -118.4452,
      "collected_at": "2026-02-14T00:00:00Z",
      "agent_id": "openclaw",
      "agent_version": "1.0.0",
      "source_type": "web"
    }
  ]
}
```

### ingest.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def approx_coord(x: float, decimals: int) -> float:
    return round(x, decimals)


def load_items(path: Optional[str]) -> List[Dict[str, Any]]:
    raw = ""
    if path:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
    else:
        raw = sys.stdin.read()

    raw = raw.strip()
    if not raw:
        raise SystemExit("input is empty (provide --input or pipe JSON to stdin)")

    obj = json.loads(raw)
    if isinstance(obj, dict) and isinstance(obj.get("items"), list):
        return list(obj["items"])
    if isinstance(obj, list):
        return list(obj)
    raise SystemExit("input must be a JSON array of items, or an object with an 'items' array")


def redact_media(items: List[Dict[str, Any]]) -> None:
    for it in items:
        it.pop("media", None)


def apply_location_policy(items: List[Dict[str, Any]], *, no_location: bool, approx_decimals: Optional[int]) -> None:
    for it in items:
        if no_location:
            it.pop("lat", None)
            it.pop("lng", None)
            continue
        if approx_decimals is not None:
            if "lat" in it and isinstance(it["lat"], (int, float)):
                it["lat"] = approx_coord(float(it["lat"]), approx_decimals)
            if "lng" in it and isinstance(it["lng"], (int, float)):
                it["lng"] = approx_coord(float(it["lng"]), approx_decimals)


def post_json(url: str, token: str, payload: Dict[str, Any], timeout_sec: int) -> Tuple[int, str]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("content-type", "application/json")
    req.add_header("authorization", f"Bearer {token}")
    req.add_header("user-agent", "cleanapp-ingest-skill/1.0.1")
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        body = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), body


def main() -> int:
    ap = argparse.ArgumentParser(description="Submit bulk problem signals to CleanApp /v1/reports:bulkIngest.")
    ap.add_argument("--base-url", default=os.environ.get("CLEANAPP_BASE_URL", "https://live.cleanapp.io"),
                    help="Base URL for CleanApp report-listener (default: https://live.cleanapp.io)")
    ap.add_argument("--input", help="Path to JSON file (or omit to read stdin)")
    ap.add_argument("--dry-run", action="store_true", help="Print payload and exit without sending")
    ap.add_argument("--no-media", action="store_true", help="Drop 'media' entries (recommended default)")
    ap.add_argument("--no-location", action="store_true", help="Remove lat/lng entirely")
    ap.add_argument("--approx-location", action="store_true", help="Round lat/lng to reduce precision (recommended default)")
    ap.add_argument("--approx-decimals", type=int, default=2, help="Decimals for --approx-location (default: 2)")
    ap.add_argument("--timeout", type=int, default=20, help="HTTP timeout seconds (default: 20)")

    args = ap.parse_args()

    token = os.environ.get("CLEANAPP_API_TOKEN", "").strip()
    if not token:
        raise SystemExit("missing required secret env CLEANAPP_API_TOKEN")

    items = load_items(args.input)

    if args.no_media:
        redact_media(items)
    approx_decimals = args.approx_decimals if args.approx_location else None
    apply_location_policy(items, no_location=args.no_location, approx_decimals=approx_decimals)

    # Ensure required source_id exists for each item.
    missing = [i for i, it in enumerate(items) if not str(it.get("source_id", "")).strip()]
    if missing:
        raise SystemExit(f"missing source_id for items at indexes: {missing}")

    payload = {"items": items}
    url = args.base_url.rstrip("/") + "/v1/reports:bulkIngest"

    if args.dry_run:
        out = {
            "url": url,
            "ts": utc_now_iso(),
            "items": items,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    status, body = post_json(url, token, payload, timeout_sec=args.timeout)
    print(body)
    if status >= 400:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### manifest.json

```json
{
  "name": "cleanapp_ingest_v1",
  "version": "1.0.1",
  "description": "Bulk submit problem signals (bugs/incidents/feedback) to CleanApp via /v1/reports:bulkIngest (quarantine by default).",
  "entrypoint": "run.sh",
  "secrets": [
    "CLEANAPP_API_TOKEN"
  ],
  "notes": {
    "data_handling": "Submits text + optional approximate location. No media by default. Supports dry-run.",
    "network": "HTTPS only (CleanApp ingest endpoint)."
  }
}
```

### openclaw-skill/build_zip.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="$DIR/dist"
mkdir -p "$OUT_DIR"

name="cleanapp_ingest_skill"
ver="$(python3 -c 'import json; print(json.load(open("'"$DIR"'/manifest.json"))["version"])')"
zip_path="$OUT_DIR/${name}_${ver}.zip"

rm -f "$zip_path"

(
  cd "$DIR"
  zip -r "$zip_path" \
    manifest.json README.md SKILL.md run.sh ingest.py examples scripts references >/dev/null
)

echo "wrote $zip_path"
```

### openclaw-skill/examples/sample_items.json

```json
{
  "items": [
    {
      "source_id": "example-signal-1",
      "title": "Login loop after password reset",
      "description": "After resetting password, users are redirected back to the login screen repeatedly. Suspect cookie/session mismatch. This is a sample payload for CleanApp ingest v1.",
      "lat": 34.0689,
      "lng": -118.4452,
      "collected_at": "2026-02-14T00:00:00Z",
      "agent_id": "openclaw",
      "agent_version": "1.0.0",
      "source_type": "web"
    }
  ]
}
```

### openclaw-skill/ingest.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def approx_coord(x: float, decimals: int) -> float:
    return round(x, decimals)


def load_items(path: Optional[str]) -> List[Dict[str, Any]]:
    raw = ""
    if path:
        with open(path, "r", encoding="utf-8") as f:
            raw = f.read()
    else:
        raw = sys.stdin.read()

    raw = raw.strip()
    if not raw:
        raise SystemExit("input is empty (provide --input or pipe JSON to stdin)")

    obj = json.loads(raw)
    if isinstance(obj, dict) and isinstance(obj.get("items"), list):
        return list(obj["items"])
    if isinstance(obj, list):
        return list(obj)
    raise SystemExit("input must be a JSON array of items, or an object with an 'items' array")


def redact_media(items: List[Dict[str, Any]]) -> None:
    for it in items:
        it.pop("media", None)


def apply_location_policy(items: List[Dict[str, Any]], *, no_location: bool, approx_decimals: Optional[int]) -> None:
    for it in items:
        if no_location:
            it.pop("lat", None)
            it.pop("lng", None)
            continue
        if approx_decimals is not None:
            if "lat" in it and isinstance(it["lat"], (int, float)):
                it["lat"] = approx_coord(float(it["lat"]), approx_decimals)
            if "lng" in it and isinstance(it["lng"], (int, float)):
                it["lng"] = approx_coord(float(it["lng"]), approx_decimals)


def post_json(url: str, token: str, payload: Dict[str, Any], timeout_sec: int) -> Tuple[int, str]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("content-type", "application/json")
    req.add_header("authorization", f"Bearer {token}")
    req.add_header("user-agent", "cleanapp-ingest-skill/1.0.1")
    with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
        body = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), body


def main() -> int:
    ap = argparse.ArgumentParser(description="Submit bulk problem signals to CleanApp /v1/reports:bulkIngest.")
    ap.add_argument("--base-url", default=os.environ.get("CLEANAPP_BASE_URL", "https://live.cleanapp.io"),
                    help="Base URL for CleanApp report-listener (default: https://live.cleanapp.io)")
    ap.add_argument("--input", help="Path to JSON file (or omit to read stdin)")
    ap.add_argument("--dry-run", action="store_true", help="Print payload and exit without sending")
    ap.add_argument("--no-media", action="store_true", help="Drop 'media' entries (recommended default)")
    ap.add_argument("--no-location", action="store_true", help="Remove lat/lng entirely")
    ap.add_argument("--approx-location", action="store_true", help="Round lat/lng to reduce precision (recommended default)")
    ap.add_argument("--approx-decimals", type=int, default=2, help="Decimals for --approx-location (default: 2)")
    ap.add_argument("--timeout", type=int, default=20, help="HTTP timeout seconds (default: 20)")

    args = ap.parse_args()

    token = os.environ.get("CLEANAPP_API_TOKEN", "").strip()
    if not token:
        raise SystemExit("missing required secret env CLEANAPP_API_TOKEN")

    items = load_items(args.input)

    if args.no_media:
        redact_media(items)
    approx_decimals = args.approx_decimals if args.approx_location else None
    apply_location_policy(items, no_location=args.no_location, approx_decimals=approx_decimals)

    # Ensure required source_id exists for each item.
    missing = [i for i, it in enumerate(items) if not str(it.get("source_id", "")).strip()]
    if missing:
        raise SystemExit(f"missing source_id for items at indexes: {missing}")

    payload = {"items": items}
    url = args.base_url.rstrip("/") + "/v1/reports:bulkIngest"

    if args.dry_run:
        out = {
            "url": url,
            "ts": utc_now_iso(),
            "items": items,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    status, body = post_json(url, token, payload, timeout_sec=args.timeout)
    print(body)
    if status >= 400:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### openclaw-skill/manifest.json

```json
{
  "name": "cleanapp_ingest_v1",
  "version": "1.0.1",
  "description": "Bulk submit problem signals (bugs/incidents/feedback) to CleanApp via /v1/reports:bulkIngest (quarantine by default).",
  "entrypoint": "run.sh",
  "secrets": [
    "CLEANAPP_API_TOKEN"
  ],
  "notes": {
    "data_handling": "Submits text + optional approximate location. No media by default. Supports dry-run.",
    "network": "HTTPS only (CleanApp ingest endpoint)."
  }
}
```

### openclaw-skill/run.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

exec python3 "$SCRIPT_DIR/ingest.py" "$@"

```

### openclaw-skill/scripts/submit_report.sh

```shell
#!/usr/bin/env bash
# CleanApp v1 single-item ingest helper (Fetcher Key System)
#
# This is a convenience wrapper around the v1 quarantine-first ingest surface:
#   POST /v1/reports:bulkIngest
#
# Notes:
# - Requires CLEANAPP_API_TOKEN (Bearer key).
# - Default behavior is quarantine-first on the backend (shadow visibility for new fetchers).
# - Supports --dry-run (no network).

set -euo pipefail

BASE_URL="${CLEANAPP_BASE_URL:-https://live.cleanapp.io}"
ENDPOINT="/v1/reports:bulkIngest"

TITLE=""
DESCRIPTION=""
LAT=""
LNG=""
SOURCE_ID=""
COLLECTED_AT=""
AGENT_ID="${CLEANAPP_AGENT_ID:-cleanapp-agent001}"
AGENT_VERSION="${CLEANAPP_AGENT_VERSION:-1.0}"
SOURCE_TYPE="${CLEANAPP_SOURCE_TYPE:-text}"
SOURCE_URL=""
DRY_RUN="false"
NO_LOCATION="false"
APPROX_LOCATION="false"
APPROX_DECIMALS="2"

usage() {
  cat <<USAGE
CleanApp v1 ingest helper

Usage:
  $0 --title "..." --description "..." [options]

Required:
  --title TEXT
  --description TEXT

Optional:
  --lat FLOAT
  --lng FLOAT
  --source-id STR           Idempotency key. If omitted, one is generated.
  --collected-at ISO8601    UTC timestamp (e.g. 2026-02-15T09:00:00Z). Defaults to now.
  --source-type STR         text|vision|sensor|web (default: ${SOURCE_TYPE})
  --source-url URL          Included verbatim in the description for context.
  --no-location             Remove lat/lng entirely
  --approx-location         Round lat/lng to reduce precision
  --approx-decimals N       Decimals for --approx-location (default: ${APPROX_DECIMALS})
  --base-url URL            Default: ${BASE_URL}
  --dry-run                 Print payload and exit without sending

Environment:
  CLEANAPP_API_TOKEN        Required unless --dry-run. Bearer token for authentication.
  CLEANAPP_BASE_URL         Optional base URL (default: https://live.cleanapp.io)
  CLEANAPP_AGENT_ID         Optional (default: cleanapp-agent001)
  CLEANAPP_AGENT_VERSION    Optional (default: 1.0)
  CLEANAPP_SOURCE_TYPE      Optional (default: text)

Examples:
  export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
  $0 --title "Broken elevator" --description "Elevator stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location

  $0 --title "Phishing page" --description "Fake login page" --source-type web --source-url "https://example.com" --dry-run
USAGE
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --title) TITLE="$2"; shift 2 ;;
    --description) DESCRIPTION="$2"; shift 2 ;;
    --lat) LAT="$2"; shift 2 ;;
    --lng) LNG="$2"; shift 2 ;;
    --source-id) SOURCE_ID="$2"; shift 2 ;;
    --collected-at) COLLECTED_AT="$2"; shift 2 ;;
    --source-type) SOURCE_TYPE="$2"; shift 2 ;;
    --source-url) SOURCE_URL="$2"; shift 2 ;;
    --no-location) NO_LOCATION="true"; shift ;;
    --approx-location) APPROX_LOCATION="true"; shift ;;
    --approx-decimals) APPROX_DECIMALS="$2"; shift 2 ;;
    --base-url) BASE_URL="$2"; shift 2 ;;
    --dry-run) DRY_RUN="true"; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 2 ;;
  esac
done

if [[ -z "${TITLE}" || -z "${DESCRIPTION}" ]]; then
  echo "Error: --title and --description are required" >&2
  usage
  exit 2
fi

if [[ -z "${COLLECTED_AT}" ]]; then
  COLLECTED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
fi

if [[ -z "${SOURCE_ID}" ]]; then
  # Idempotency key. Caller can override to make retries safe.
  SOURCE_ID="openclaw_${AGENT_ID}_$(date -u +%Y%m%dT%H%M%S)_$(head -c 8 /dev/urandom | xxd -p)"
fi

if [[ "${NO_LOCATION}" == "true" ]]; then
  LAT=""; LNG=""
fi

if [[ "${APPROX_LOCATION}" == "true" ]]; then
  if [[ -n "${LAT}" ]]; then
    LAT="$(python3 - <<PY
import sys
print(round(float(sys.argv[1]), int(sys.argv[2])))
PY
"${LAT}" "${APPROX_DECIMALS}")"
  fi
  if [[ -n "${LNG}" ]]; then
    LNG="$(python3 - <<PY
import sys
print(round(float(sys.argv[1]), int(sys.argv[2])))
PY
"${LNG}" "${APPROX_DECIMALS}")"
  fi
fi

if [[ -n "${SOURCE_URL}" ]]; then
  DESCRIPTION="${DESCRIPTION}\n\nSource URL: ${SOURCE_URL}"
fi

payload="$(
python3 - <<PY
import json
import sys

payload = {
  "items": [
    {
      "source_id": sys.argv[1],
      "title": sys.argv[2],
      "description": sys.argv[3],
      "collected_at": sys.argv[4],
      "agent_id": sys.argv[5],
      "agent_version": sys.argv[6],
      "source_type": sys.argv[7],
    }
  ]
}

lat = sys.argv[8]
lng = sys.argv[9]
if lat.strip() and lng.strip():
  payload["items"][0]["lat"] = float(lat)
  payload["items"][0]["lng"] = float(lng)

print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
PY
"${SOURCE_ID}" "${TITLE}" "${DESCRIPTION}" "${COLLECTED_AT}" "${AGENT_ID}" "${AGENT_VERSION}" "${SOURCE_TYPE}" "${LAT}" "${LNG}"
)"

url="${BASE_URL%/}${ENDPOINT}"

if [[ "${DRY_RUN}" == "true" ]]; then
  echo "=== DRY RUN (no network) ==="
  echo "URL: ${url}"
  echo "Token: ${CLEANAPP_API_TOKEN:+set (hidden)}"
  echo "Payload:" 
  echo "${payload}" | python3 -m json.tool 2>/dev/null || echo "${payload}"
  exit 0
fi

if [[ -z "${CLEANAPP_API_TOKEN:-}" ]]; then
  echo "Error: missing CLEANAPP_API_TOKEN env var" >&2
  exit 2
fi

echo "Submitting 1 item to ${url} (source_id=${SOURCE_ID})"
resp="$(
  curl -sS -w "\n%{http_code}" \
    -X POST "${url}" \
    -H "authorization: Bearer ${CLEANAPP_API_TOKEN}" \
    -H "content-type: application/json" \
    -d "${payload}"
)"

http_code="$(echo "${resp}" | tail -n 1)"
body="$(echo "${resp}" | sed '$d')"

if [[ "${http_code}" =~ ^2 ]]; then
  echo "OK (http=${http_code})"
  echo "${body}"
  exit 0
fi

echo "ERROR (http=${http_code})" >&2
printf '%s\n' "${body}" >&2
exit 1
```

### run.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

exec python3 "$SCRIPT_DIR/ingest.py" "$@"

```

### scripts/submit_report.sh

```shell
#!/usr/bin/env bash
# CleanApp v1 single-item ingest helper (Fetcher Key System)
#
# This is a convenience wrapper around the v1 quarantine-first ingest surface:
#   POST /v1/reports:bulkIngest
#
# Notes:
# - Requires CLEANAPP_API_TOKEN (Bearer key).
# - Default behavior is quarantine-first on the backend (shadow visibility for new fetchers).
# - Supports --dry-run (no network).

set -euo pipefail

BASE_URL="${CLEANAPP_BASE_URL:-https://live.cleanapp.io}"
ENDPOINT="/v1/reports:bulkIngest"

TITLE=""
DESCRIPTION=""
LAT=""
LNG=""
SOURCE_ID=""
COLLECTED_AT=""
AGENT_ID="${CLEANAPP_AGENT_ID:-cleanapp-agent001}"
AGENT_VERSION="${CLEANAPP_AGENT_VERSION:-1.0}"
SOURCE_TYPE="${CLEANAPP_SOURCE_TYPE:-text}"
SOURCE_URL=""
DRY_RUN="false"
NO_LOCATION="false"
APPROX_LOCATION="false"
APPROX_DECIMALS="2"

usage() {
  cat <<USAGE
CleanApp v1 ingest helper

Usage:
  $0 --title "..." --description "..." [options]

Required:
  --title TEXT
  --description TEXT

Optional:
  --lat FLOAT
  --lng FLOAT
  --source-id STR           Idempotency key. If omitted, one is generated.
  --collected-at ISO8601    UTC timestamp (e.g. 2026-02-15T09:00:00Z). Defaults to now.
  --source-type STR         text|vision|sensor|web (default: ${SOURCE_TYPE})
  --source-url URL          Included verbatim in the description for context.
  --no-location             Remove lat/lng entirely
  --approx-location         Round lat/lng to reduce precision
  --approx-decimals N       Decimals for --approx-location (default: ${APPROX_DECIMALS})
  --base-url URL            Default: ${BASE_URL}
  --dry-run                 Print payload and exit without sending

Environment:
  CLEANAPP_API_TOKEN        Required unless --dry-run. Bearer token for authentication.
  CLEANAPP_BASE_URL         Optional base URL (default: https://live.cleanapp.io)
  CLEANAPP_AGENT_ID         Optional (default: cleanapp-agent001)
  CLEANAPP_AGENT_VERSION    Optional (default: 1.0)
  CLEANAPP_SOURCE_TYPE      Optional (default: text)

Examples:
  export CLEANAPP_API_TOKEN="cleanapp_fk_live_..."
  $0 --title "Broken elevator" --description "Elevator stuck on floor 3" --lat 34.0702 --lng -118.4441 --approx-location

  $0 --title "Phishing page" --description "Fake login page" --source-type web --source-url "https://example.com" --dry-run
USAGE
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --title) TITLE="$2"; shift 2 ;;
    --description) DESCRIPTION="$2"; shift 2 ;;
    --lat) LAT="$2"; shift 2 ;;
    --lng) LNG="$2"; shift 2 ;;
    --source-id) SOURCE_ID="$2"; shift 2 ;;
    --collected-at) COLLECTED_AT="$2"; shift 2 ;;
    --source-type) SOURCE_TYPE="$2"; shift 2 ;;
    --source-url) SOURCE_URL="$2"; shift 2 ;;
    --no-location) NO_LOCATION="true"; shift ;;
    --approx-location) APPROX_LOCATION="true"; shift ;;
    --approx-decimals) APPROX_DECIMALS="$2"; shift 2 ;;
    --base-url) BASE_URL="$2"; shift 2 ;;
    --dry-run) DRY_RUN="true"; shift ;;
    --help|-h) usage; exit 0 ;;
    *) echo "Unknown option: $1"; usage; exit 2 ;;
  esac
done

if [[ -z "${TITLE}" || -z "${DESCRIPTION}" ]]; then
  echo "Error: --title and --description are required" >&2
  usage
  exit 2
fi

if [[ -z "${COLLECTED_AT}" ]]; then
  COLLECTED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
fi

if [[ -z "${SOURCE_ID}" ]]; then
  # Idempotency key. Caller can override to make retries safe.
  SOURCE_ID="openclaw_${AGENT_ID}_$(date -u +%Y%m%dT%H%M%S)_$(head -c 8 /dev/urandom | xxd -p)"
fi

if [[ "${NO_LOCATION}" == "true" ]]; then
  LAT=""; LNG=""
fi

if [[ "${APPROX_LOCATION}" == "true" ]]; then
  if [[ -n "${LAT}" ]]; then
    LAT="$(python3 - <<PY
import sys
print(round(float(sys.argv[1]), int(sys.argv[2])))
PY
"${LAT}" "${APPROX_DECIMALS}")"
  fi
  if [[ -n "${LNG}" ]]; then
    LNG="$(python3 - <<PY
import sys
print(round(float(sys.argv[1]), int(sys.argv[2])))
PY
"${LNG}" "${APPROX_DECIMALS}")"
  fi
fi

if [[ -n "${SOURCE_URL}" ]]; then
  DESCRIPTION="${DESCRIPTION}\n\nSource URL: ${SOURCE_URL}"
fi

payload="$(
python3 - <<PY
import json
import sys

payload = {
  "items": [
    {
      "source_id": sys.argv[1],
      "title": sys.argv[2],
      "description": sys.argv[3],
      "collected_at": sys.argv[4],
      "agent_id": sys.argv[5],
      "agent_version": sys.argv[6],
      "source_type": sys.argv[7],
    }
  ]
}

lat = sys.argv[8]
lng = sys.argv[9]
if lat.strip() and lng.strip():
  payload["items"][0]["lat"] = float(lat)
  payload["items"][0]["lng"] = float(lng)

print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
PY
"${SOURCE_ID}" "${TITLE}" "${DESCRIPTION}" "${COLLECTED_AT}" "${AGENT_ID}" "${AGENT_VERSION}" "${SOURCE_TYPE}" "${LAT}" "${LNG}"
)"

url="${BASE_URL%/}${ENDPOINT}"

if [[ "${DRY_RUN}" == "true" ]]; then
  echo "=== DRY RUN (no network) ==="
  echo "URL: ${url}"
  echo "Token: ${CLEANAPP_API_TOKEN:+set (hidden)}"
  echo "Payload:" 
  echo "${payload}" | python3 -m json.tool 2>/dev/null || echo "${payload}"
  exit 0
fi

if [[ -z "${CLEANAPP_API_TOKEN:-}" ]]; then
  echo "Error: missing CLEANAPP_API_TOKEN env var" >&2
  exit 2
fi

echo "Submitting 1 item to ${url} (source_id=${SOURCE_ID})"
resp="$(
  curl -sS -w "\n%{http_code}" \
    -X POST "${url}" \
    -H "authorization: Bearer ${CLEANAPP_API_TOKEN}" \
    -H "content-type: application/json" \
    -d "${payload}"
)"

http_code="$(echo "${resp}" | tail -n 1)"
body="$(echo "${resp}" | sed '$d')"

if [[ "${http_code}" =~ ^2 ]]; then
  echo "OK (http=${http_code})"
  echo "${body}"
  exit 0
fi

echo "ERROR (http=${http_code})" >&2
printf '%s\n' "${body}" >&2
exit 1
```

