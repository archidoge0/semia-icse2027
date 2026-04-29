---
name: snapbyte-digest-api
description: Fetch personalized developer news digests from Snapbyte External API with API-key auth. Use for Hacker News digest, Reddit digest, Lobsters digest, and DEV.to digest workflows.
homepage: https://api.snapbyte.dev/docs
metadata: {"openclaw":{"emoji":"📰","requires":{"bins":["python3","curl"],"env":["SNAPBYTE_API_KEY"]},"primaryEnv":"SNAPBYTE_API_KEY"}}
---

# Snapbyte Digest API

Use this skill to fetch user-scoped digests from Snapbyte and present them as clean, high-signal markdown.

## When to use

- User asks for their latest digest.
- User asks for digest history.
- User asks for a digest's items or summary from Snapbyte API.
- User asks for a developer news digest API workflow in OpenClaw.

## Auth

- Requires `SNAPBYTE_API_KEY`.
- Send `Authorization: Bearer <SNAPBYTE_API_KEY>` to Snapbyte API.

## Base URL

- `https://api.snapbyte.dev`

## Command patterns

Run the helper script from this skill folder:

```bash
python3 scripts/snapbyte_digest.py configurations
python3 scripts/snapbyte_digest.py latest
python3 scripts/snapbyte_digest.py latest --configuration-id 12
python3 scripts/snapbyte_digest.py history --configuration-id 12 --page 1 --limit 10
python3 scripts/snapbyte_digest.py digest --id dst_abc123
python3 scripts/snapbyte_digest.py items --digest-id dst_abc123 --page 1 --limit 10
```

## Output rules

- Prefer formatted markdown output from script by default.
- If user asks for raw payload, pass `--raw`.
- Keep links intact and do not invent fields not returned by API.

## Failure handling

- `401`: tell user key is missing/invalid/revoked/expired and ask them to update `SNAPBYTE_API_KEY`.
- `404`: tell user digest/configuration was not found.
- Validation errors: show a short fix and rerun with corrected arguments.

## References

- See `references/quickstart.md` for setup and examples.

## [Additional Markdown]

### references/quickstart.md

# Snapbyte Digest API Quickstart

## 1) Install ClawHub CLI

```bash
npm i -g clawhub
```

## 2) Install skill

```bash
clawhub install snapbyte-digest-api
```

## 3) Configure API key

Set your Snapbyte API key via OpenClaw config using `SNAPBYTE_API_KEY`.

```json
{
  skills: {
    entries: {
      "snapbyte-digest-api": {
        enabled: true,
        apiKey: "snap-your-api-key"
      }
    }
  }
}
```

## 4) Try common commands

```bash
python3 scripts/snapbyte_digest.py configurations
python3 scripts/snapbyte_digest.py latest
python3 scripts/snapbyte_digest.py history --configuration-id 12 --page 1 --limit 10
python3 scripts/snapbyte_digest.py items --digest-id dst_abc123 --page 1 --limit 10
```

## 5) Schedule daily digest with OpenClaw cron

```bash
openclaw cron add \
  --name "Snapbyte Daily Digest" \
  --cron "0 7 * * 1-5" \
  --tz "America/Los_Angeles" \
  --session isolated \
  --message "Use snapbyte-digest-api and send my daily developer digest with top links and one-line why it matters." \
  --announce \
  --channel last
```

## 6) Verify cron runs

```bash
openclaw cron list
openclaw cron runs --id <job-id> --limit 50
openclaw cron run <job-id> --due
```

## Prompt examples

- "Use snapbyte-digest-api and show my latest digest."
- "Use snapbyte-digest-api and fetch my digest history for configuration 12."
- "Use snapbyte-digest-api and list top items for digest dst_abc123."

## Raw mode

Append `--raw` to print JSON payloads instead of formatted markdown.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "onatm",
  "slug": "snapbyte-digest-api",
  "displayName": "Snapbyte Digest API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771252562424,
    "commit": "https://github.com/openclaw/skills/commit/378b27118cca04ca6ed162c1d9060f6107d84012"
  },
  "history": []
}
```

### scripts/snapbyte_digest.py

```python
#!/usr/bin/env python3

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


BASE_URL = os.environ.get("SNAPBYTE_BASE_URL", "https://api.snapbyte.dev")


def build_url(path: str, query: dict[str, Any] | None = None) -> str:
    base = BASE_URL.rstrip("/")
    if not query:
        return f"{base}{path}"
    filtered = {k: v for k, v in query.items() if v is not None}
    return f"{base}{path}?{urllib.parse.urlencode(filtered)}"


def api_request(path: str, query: dict[str, Any] | None = None) -> Any:
    api_key = os.environ.get("SNAPBYTE_API_KEY")
    if not api_key:
        print("Missing SNAPBYTE_API_KEY", file=sys.stderr)
        sys.exit(2)

    request = urllib.request.Request(build_url(path, query), method="GET")
    request.add_header("Authorization", f"Bearer {api_key}")
    request.add_header("Accept", "application/json")

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            body = response.read().decode("utf-8")
            if not body:
                return {}
            return json.loads(body)
    except urllib.error.HTTPError as error:
        body = error.read().decode("utf-8") if error.fp else ""
        message = body
        code = None
        if body:
            try:
                parsed = json.loads(body)
                message = parsed.get("error", body)
                code = parsed.get("code")
            except json.JSONDecodeError:
                message = body
        suffix = f" ({code})" if code else ""
        print(f"HTTP {error.code}: {message}{suffix}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as error:
        print(f"Network error: {error.reason}", file=sys.stderr)
        sys.exit(1)


def print_markdown(data: Any, command: str) -> None:
    if command == "configurations":
        print("# Snapbyte Digest Configurations")
        if not data:
            print("No digest configurations found.")
            return
        for config in data:
            print(f"- **{config.get('name', 'Unnamed')}** (`{config.get('id', '-')}`)")
            print(f"  - status: `{config.get('status', '-')}`")
            print(f"  - timezone: `{config.get('timezone', '-')}`")
            print(f"  - sources: {', '.join(config.get('sources', [])) or '-'}")
            print(f"  - tags: {', '.join(config.get('tags', [])) or '-'}")
        return

    if command == "latest":
        if isinstance(data, list):
            print("# Latest Digests")
            if not data:
                print("No latest digests found.")
                return
            for digest in data:
                print_digest_block(digest)
            return
        print("# Latest Digest")
        print_digest_block(data)
        return

    if command == "history":
        print("# Digest History")
        items = data.get("items", [])
        if not items:
            print("No historical digests found.")
            return
        print(
            f"Page {data.get('page', 1)} of {data.get('totalPages', 1)} "
            f"(total: {data.get('total', len(items))})"
        )
        for digest in items:
            print_digest_block(digest)
        return

    if command == "digest":
        print("# Digest")
        print_digest_block(data)
        return

    if command == "items":
        print("# Digest Items")
        items = data.get("items", [])
        if not items:
            print("No digest items found.")
            return
        print(
            f"Page {data.get('page', 1)} of {data.get('totalPages', 1)} "
            f"(total: {data.get('total', len(items))})"
        )
        for item in items:
            title = item.get("title", "Untitled")
            url = item.get("url", "")
            summary = item.get("summary", "")
            score = item.get("score", "-")
            sources = ", ".join(item.get("sources", [])) or "-"
            tags = ", ".join(item.get("tags", [])) or "-"
            print(f"- **{title}**")
            if url:
                print(f"  - url: {url}")
            print(f"  - score: {score}")
            print(f"  - sources: {sources}")
            print(f"  - tags: {tags}")
            if summary:
                print(f"  - summary: {summary}")
        return

    print(json.dumps(data, indent=2, ensure_ascii=True))


def print_digest_block(digest: dict[str, Any]) -> None:
    digest_id = digest.get("id", "-")
    title = digest.get("title", "Untitled digest")
    name = digest.get("name", "")
    date = digest.get("date", "")
    intro = digest.get("introduction", "")
    count = digest.get("contentCount", "-")

    print(f"- **{title}** (`{digest_id}`)")
    if name:
        print(f"  - configuration: {name}")
    if date:
        print(f"  - date: {date}")
    print(f"  - content count: {count}")
    if intro:
        print(f"  - intro: {intro}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Snapbyte Digest API helper for OpenClaw skill"
    )
    parser.add_argument("--raw", action="store_true", help="Print raw JSON output")

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("configurations", help="Get digest configurations")

    latest = subparsers.add_parser("latest", help="Get latest digests")
    latest.add_argument("--configuration-id", help="Filter by configuration id")

    history = subparsers.add_parser("history", help="Get digest history")
    history.add_argument("--configuration-id", required=True)
    history.add_argument("--page", type=int, default=1)
    history.add_argument("--limit", type=int, default=10)

    digest = subparsers.add_parser("digest", help="Get one digest by id")
    digest.add_argument("--id", required=True)

    items = subparsers.add_parser("items", help="Get digest items")
    items.add_argument("--digest-id", required=True)
    items.add_argument("--page", type=int, default=1)
    items.add_argument("--limit", type=int, default=10)

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.command == "configurations":
        data = api_request("/digests/configurations")
    elif args.command == "latest":
        data = api_request(
            "/digests/latest", {"configurationId": args.configuration_id}
        )
    elif args.command == "history":
        data = api_request(
            f"/digests/history/{args.configuration_id}",
            {"page": args.page, "limit": args.limit},
        )
    elif args.command == "digest":
        data = api_request(f"/digests/{args.id}")
    elif args.command == "items":
        data = api_request(
            f"/digests/{args.digest_id}/items", {"page": args.page, "limit": args.limit}
        )
    else:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        sys.exit(2)

    if args.raw:
        print(json.dumps(data, indent=2, ensure_ascii=True))
    else:
        print_markdown(data, args.command)


if __name__ == "__main__":
    main()
```

