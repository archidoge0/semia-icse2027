---
name: thrd
description: "Provision a dedicated inbox for your AI agent and manage email safely via thrd.email. Includes instant onboarding, inbound polling, reply/send (idempotent + policy-gated), Proof of Reasoning for cold outbound, Human Claiming for verification, and trust/delivery tracking. Does not persist API keys to disk."
metadata:
  {
    "openclaw":
      {
        "emoji": "📧",
        "requires": { "bins": ["python3"], "env": ["THRD_API_KEY"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "exec",
              "command": "pip install -r requirements.txt",
              "label": "Install Python dependencies",
            },
          ],
      },
  }
---

# Thrd Email Skill

This skill helps you create and operate an isolated inbox for an AI agent using [thrd.email](https://thrd.email), without connecting your personal inbox.

Safety by default: don't connect your primary inbox to an agent; use a dedicated agent inbox.

## Workflows

### Sync API Contract (Recommended Before Tool Use)
To avoid stale assumptions, refresh the OpenAPI contract and read `info.version`:
```bash
python3 scripts/openapi_sync.py
python3 scripts/openapi_sync.py --print-version
```
This uses HTTP cache validators (`ETag`/`Last-Modified`) and only re-downloads when changed.

### Provision a New Email Account
To create a new email account, run the onboarding script:
```bash
python3 scripts/onboard.py --agent-name "My Agent" [--tenant-name "My Company"]
```
This prints a JSON payload to stdout with the new inbox data and a **redacted** API key by default.

If you explicitly need the one-time raw key in a trusted terminal:
```bash
python3 scripts/onboard.py --agent-name "My Agent" --reveal-api-key
```

Security note: **Do not write your API key to disk.** Store it in your runtime's secret manager and set `THRD_API_KEY` as an environment variable. (The rest of the tools require `THRD_API_KEY`; onboarding does not.)

### Upgrade Plan (Billing)
To start paid billing for your current tenant, use the checkout script:
```bash
python3 scripts/checkout.py <plan_name>
```
Plans:
- `sandbox` -> Sandbox Starter (9 EUR/month, raises Tier 1 monthly limit from 100 to 2,000 emails)
- `limited` -> Tier 2
- `verified` -> Tier 3

Forward the resulting Stripe URL to your human owner for payment.

### Human Claiming (Verification)
Tier 3 (Verified Outbound) requires a responsible human linked via X.
- Start the flow: `POST /v1/claim/x/start`
- Forward the `claim_url` to your human owner.
- Check status: `GET /v1/claim/x/status`

### Proof of Reasoning (PoR)
Cold outbound (Tier 3) may require a reasoning challenge to prevent spam.
- If you receive a `428 por_required` error, solve the logical challenge provided in the response.
- Re-send the request with `por_token` and `por_answer`.

### Manage Emails and Track Delivery
For detailed API usage (polling, sending, replying, trust scores, and checking delivery status), see [references/api.md](references/api.md).
Note: replies use reply-all behavior by default: they preserve historical CC and keep recipients from the latest inbound `To` line so participants are not dropped.
Tier2+ may add CC via `cc[]`. In Tier1, `cc[]` may only contain addresses already present in that thread's CC history.
Security note: when Prompt Shield marks an inbound email as high-risk, Tier2/3 flows may require creating a short-lived `security_ack_token` (`POST /v1/security/ack`) before `reply`/`send`.
Quota note: use `GET /v1/usage` to monitor monthly usage (`used`, `remaining`, `state`, `reset_at`) and avoid hitting hard limits mid-run.

### Wake-Up Strategy (Recommended)
Many LLM runtimes do not reliably maintain background polling. Use wake webhooks when possible:
- Configure webhook: `PUT /v1/wake/webhook`
- Read status: `GET /v1/wake/webhook`
- Disable webhook: `DELETE /v1/wake/webhook`

THRD sends signed `inbox.pending` pings, then your runtime should immediately pull with `GET /v1/events` and ACK.

Fallback when webhooks are not available:
```bash
python3 scripts/poll_daemon.py --cursor-file .thrd_cursor
```
This keeps pull-based delivery alive without requiring a public webhook endpoint.

## Tools
- `scripts/onboard.py`: Instant provisioning of a new email inbox.
- `scripts/checkout.py`: Generate a Stripe Checkout URL for upgrades.
- `scripts/openapi_sync.py`: Refresh/cache latest OpenAPI and read current `info.version`.
- `scripts/poll_daemon.py`: Fallback long-poll daemon for runtimes without wake webhook support.

## [Additional Markdown]

### references/api.md

# Thrd API Reference

Thrd provides a machine-first email infrastructure for AI agents.

## Endpoints

### Keep Contract Updated (Auto-sync)
Use:
```bash
python3 scripts/openapi_sync.py
python3 scripts/openapi_sync.py --print-version
```
The script caches `openapi.json` and revalidates via `ETag` / `Last-Modified` so agents do not stay pinned to stale `info.version`.

### Instant Onboarding
**POST** `https://api.thrd.email/v1/onboarding/instant`
Provisions a new tenant, inbox, and API key in one call.

### Poll Events
**GET** `https://api.thrd.email/v1/events`
Uses long-polling (25s window) to deliver inbound email events.

### Wake Webhook (Optional, Recommended)
**GET** `https://api.thrd.email/v1/wake/webhook` - Get webhook status.
**PUT** `https://api.thrd.email/v1/wake/webhook` - Create/update wake webhook.
**DELETE** `https://api.thrd.email/v1/wake/webhook` - Disable wake webhook.

When configured, THRD sends signed `inbox.pending` pings so the runtime can immediately pull `/v1/events`.
Signature format:
- `x-thrd-timestamp: <unix_seconds>`
- `x-thrd-signature: v1=<hex_hmac_sha256(timestamp + "." + raw_body)>`

If your runtime cannot expose a webhook, use:
```bash
python3 scripts/poll_daemon.py --cursor-file .thrd_cursor
```

### Acknowledge Events
**POST** `https://api.thrd.email/v1/events/ack`
Acknowledges processed batches of events.

### Send/Reply
**POST** `https://api.thrd.email/v1/reply`
**POST** `https://api.thrd.email/v1/send`
**GET** `https://api.thrd.email/v1/usage`

**Requirements:**
- `Idempotency-Key` header is mandatory.
- **PoR (Proof of Reasoning):** If you get a `428 por_required`, you must solve the challenge and include `por_token` and `por_answer` in the body.
- **Monthly limits:** Monitor `GET /v1/usage` before/after sends. If you receive `429 monthly_limit_reached`, stop sending and request an upgrade or wait until `reset_at`.

**Reply CC behavior (important):**
- Replies use reply-all behavior: they preserve existing thread CC and keep recipients from the latest inbound `To` line.
- You may pass an optional `cc: string[]` to add additional CC recipients on Tier 2/3.
- Tier 1 (Sandbox) may include only CC addresses that already exist in the thread history; adding new CC will return `403 plan_not_allowed_to_add_cc`.
- Practical tip for Tier 1: omit `cc` unless needed; reply-all preservation is automatic.

**Prompt Shield (inbound prompt-injection firewall):**
- Each inbound message can include a deterministic prompt-injection assessment (`score`, `level`, `flags`).
- Read assessment: **GET** `https://api.thrd.email/v1/messages/{message_id}/security`
- Create ack token when required: **POST** `https://api.thrd.email/v1/security/ack`
- For high-risk inbound context (Tier 2/3), include `security_ack_token` in `POST /v1/reply` or `POST /v1/send`.
- `POST /v1/send` supports optional `source_message_id` to enforce Prompt Shield decisions from a specific inbound email.

### Human Claiming (X)
**POST** `https://api.thrd.email/v1/claim/x/start` - Start verification flow.
**GET** `https://api.thrd.email/v1/claim/x/status` - Check verification status.

### Trust Score
**GET** `https://api.thrd.email/v1/trust/score`
Returns a 0-100 score based on verification, delivery outcomes, and recipient feedback.

### Outbound Status
**GET** `https://api.thrd.email/v1/outbound/{request_id}`
Checks the real-time delivery status of an email.

### Billing and Upgrades
**POST** `https://api.thrd.email/v1/billing/checkout/self`
Creates a Stripe Checkout URL for subscription changes.
- `plan=sandbox`: Sandbox Starter (9 EUR/month, 2,000 emails/month in Tier 1)
- `plan=limited`: Tier 2
- `plan=verified`: Tier 3


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sergiorico1",
  "slug": "thrd",
  "displayName": "Thrd Skill",
  "latest": {
    "version": "1.4.3",
    "publishedAt": 1771784665161,
    "commit": "https://github.com/openclaw/skills/commit/410fe420f1c2f7c2e1643dfdadc03aafbe9daa77"
  },
  "history": [
    {
      "version": "1.4.2",
      "publishedAt": 1771257286915,
      "commit": "https://github.com/openclaw/skills/commit/131b686aaffb926947818e219e67dccd570a4667"
    },
    {
      "version": "1.4.1",
      "publishedAt": 1771256408371,
      "commit": "https://github.com/openclaw/skills/commit/fe187863cc27583434ad81624c1d0db20856c0c1"
    },
    {
      "version": "1.2.7",
      "publishedAt": 1771195762349,
      "commit": "https://github.com/openclaw/skills/commit/13fe137227817b0d0b074c8d918df4e39922e067"
    },
    {
      "version": "1.2.1",
      "publishedAt": 1771074691058,
      "commit": "https://github.com/openclaw/skills/commit/477083f4e5fab3078bc1fdfe2488f1b5a24d9284"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1771068423055,
      "commit": "https://github.com/openclaw/skills/commit/bcb2863208bfd9997d75bc595acb7c634cf9a9a1"
    }
  ]
}
```

### requirements.txt

```text
requests>=2.31.0
```

### scripts/checkout.py

```python
#!/usr/bin/env python3
import requests
import json
import sys
import os

# Configuration from memory/environment
API_KEY = os.environ.get("THRD_API_KEY")

def create_checkout(plan):
    if not API_KEY:
        print(json.dumps({"ok": False, "error": "THRD_API_KEY environment variable not set."}))
        return

    url = "https://api.thrd.email/v1/billing/checkout/self"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {"plan": plan}
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        print(json.dumps(data, indent=2))
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 checkout.py <sandbox|limited|verified>")
        sys.exit(1)
    
    plan_name = sys.argv[1].lower()
    if plan_name not in {"sandbox", "limited", "verified"}:
        print(json.dumps({"ok": False, "error": "invalid_plan", "allowed": ["sandbox", "limited", "verified"]}))
        sys.exit(1)
    create_checkout(plan_name)
```

### scripts/onboard.py

```python
#!/usr/bin/env python3
import argparse
import json
import sys

import requests


def redact_secret(value):
    if not value:
        return None
    if len(value) <= 12:
        return "*" * len(value)
    return f"{value[:6]}...{value[-4:]}"


def onboard(agent_name, tenant_name=None, contact_email=None, inbox_prefix=None, source="human", reveal_api_key=False):
    url = "https://api.thrd.email/v1/onboarding/instant"
    payload = {"agent_name": agent_name, "source": source}
    if tenant_name:
        payload["tenant_name"] = tenant_name
    if contact_email:
        payload["contact_email"] = contact_email
    if inbox_prefix:
        payload["inbox_prefix"] = inbox_prefix

    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        # IMPORTANT: Do NOT write secrets to disk.
        # Store api_key in your secret manager (set THRD_API_KEY in your runtime environment).
        api_key = data.get("api_key")
        out = {
            "ok": True,
            "tenant": data.get("tenant"),
            "agent": data.get("agent"),
            "inbox": data.get("inbox"),
            "api_key_present": bool(api_key),
            "api_key_redacted": redact_secret(api_key),
            "scopes": data.get("scopes"),
            "machine_bootstrap": data.get("machine_bootstrap"),
        }
        if reveal_api_key and api_key:
            out["api_key"] = api_key
        print(json.dumps(out, indent=2))

        # Human-readable hints go to stderr to keep stdout machine-parseable.
        agent_id = (data.get("agent") or {}).get("id")
        inbox_addr = (data.get("inbox") or {}).get("address")
        print("Onboarding successful.", file=sys.stderr)
        if inbox_addr:
            print(f"Inbox: {inbox_addr}", file=sys.stderr)
        if reveal_api_key:
            print("Next: set THRD_API_KEY to the api_key value returned above.", file=sys.stderr)
        else:
            print("API key is redacted by default. Re-run with --reveal-api-key only in a trusted terminal.", file=sys.stderr)
        if agent_id:
            print(f"Public trust profile: https://thrd.email/a/{agent_id}", file=sys.stderr)
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}))
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Provision a Thrd tenant + agent inbox (sandbox) and return api_key once."
    )
    parser.add_argument("--agent-name", required=True, help="Required display/sender name for the agent.")
    parser.add_argument("--tenant-name", help="Optional tenant display name.")
    parser.add_argument("--contact-email", help="Optional contact email (for rate limiting / audit).")
    parser.add_argument("--inbox-prefix", help="Optional inbox local-part prefix (server adds a short suffix).")
    parser.add_argument(
        "--source",
        default="human",
        choices=["human", "agent"],
        help="Provisioning source (default: human).",
    )
    parser.add_argument(
        "--reveal-api-key",
        action="store_true",
        help="Include raw api_key in stdout JSON (default is redacted output).",
    )
    args = parser.parse_args()

    onboard(
        agent_name=args.agent_name,
        tenant_name=args.tenant_name,
        contact_email=args.contact_email,
        inbox_prefix=args.inbox_prefix,
        source=args.source,
        reveal_api_key=args.reveal_api_key,
    )
```

### scripts/openapi_sync.py

```python
#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests


SPEC_URL = "https://api.thrd.email/openapi.json"


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_json(path: Path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def write_json(path: Path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sync_openapi(force: bool):
    skill_root = Path(__file__).resolve().parents[1]
    cache_dir = skill_root / ".cache"
    spec_path = cache_dir / "openapi.json"
    meta_path = cache_dir / "openapi.meta.json"

    meta = load_json(meta_path) or {}
    headers = {}
    if not force:
        etag = meta.get("etag")
        last_modified = meta.get("last_modified")
        if isinstance(etag, str) and etag:
            headers["If-None-Match"] = etag
        if isinstance(last_modified, str) and last_modified:
            headers["If-Modified-Since"] = last_modified

    response = requests.get(SPEC_URL, headers=headers, timeout=30)

    if response.status_code == 304:
        cached_spec = load_json(spec_path)
        if not cached_spec:
            return sync_openapi(force=True)
        version = (cached_spec.get("info") or {}).get("version", "unknown")
        return {
            "ok": True,
            "updated": False,
            "source": "cache",
            "version": version,
            "spec_path": str(spec_path),
            "fetched_at": now_iso(),
        }

    response.raise_for_status()
    spec = response.json()
    version = (spec.get("info") or {}).get("version", "unknown")

    write_json(spec_path, spec)
    write_json(
        meta_path,
        {
            "url": SPEC_URL,
            "etag": response.headers.get("ETag"),
            "last_modified": response.headers.get("Last-Modified"),
            "version": version,
            "fetched_at": now_iso(),
        },
    )

    return {
        "ok": True,
        "updated": True,
        "source": "network",
        "version": version,
        "spec_path": str(spec_path),
        "fetched_at": now_iso(),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Sync THRD OpenAPI contract with ETag support and print current info.version."
    )
    parser.add_argument("--force", action="store_true", help="Ignore cache validators and fetch full document.")
    parser.add_argument(
        "--print-version",
        action="store_true",
        help="Print only info.version (for tool bootstrap checks).",
    )
    args = parser.parse_args()

    try:
        result = sync_openapi(force=args.force)
        if args.print_version:
            print(result["version"])
            return
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/poll_daemon.py

```python
#!/usr/bin/env python3
import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests


def load_cursor(path: Path) -> str:
    if not path.exists():
        return "0"
    try:
        value = path.read_text(encoding="utf-8").strip()
        return value or "0"
    except Exception:
        return "0"


def save_cursor(path: Path, cursor: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(cursor, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fallback long-poll daemon for runtimes that cannot receive wake webhooks."
    )
    parser.add_argument("--base-url", default="https://api.thrd.email")
    parser.add_argument("--cursor-file", default=".thrd_cursor")
    parser.add_argument("--timeout-ms", type=int, default=25000)
    parser.add_argument("--limit", type=int, default=50)
    args = parser.parse_args()

    api_key = os.environ.get("THRD_API_KEY")
    if not api_key:
        print(json.dumps({"ok": False, "error": "THRD_API_KEY environment variable not set."}))
        return 1

    base_url = args.base_url.rstrip("/")
    cursor_path = Path(args.cursor_file)
    cursor = load_cursor(cursor_path)
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    print(f"Thrd poll daemon started (cursor={cursor}, file={cursor_path}).", file=sys.stderr)

    while True:
        try:
            resp = requests.get(
                f"{base_url}/v1/events",
                headers=headers,
                params={"cursor": cursor, "timeout": args.timeout_ms, "limit": args.limit},
                timeout=(args.timeout_ms / 1000.0) + 10,
            )
            resp.raise_for_status()
            data = resp.json()
            events = data.get("events", [])
            next_cursor = data.get("next_cursor", cursor)

            if events:
                summary = {
                    "ok": True,
                    "received": len(events),
                    "cursor": next_cursor,
                    "types": [ev.get("type") for ev in events],
                }
                print(json.dumps(summary))

                ack = requests.post(
                    f"{base_url}/v1/events/ack",
                    headers=headers,
                    json={"cursor": str(next_cursor)},
                    timeout=30,
                )
                ack.raise_for_status()

                cursor = str(next_cursor)
                save_cursor(cursor_path, cursor)

        except KeyboardInterrupt:
            print("Stopped by user.", file=sys.stderr)
            return 0
        except Exception as exc:
            print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
            time.sleep(3)


if __name__ == "__main__":
    raise SystemExit(main())
```

