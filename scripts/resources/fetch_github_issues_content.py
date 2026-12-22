#!/usr/bin/env python3
"""Fetch GitHub Issue body/content for rows in clawhub-issues-classified CSV.

The file resources/clawhub-issues-classified-2026_02_26.csv is not produced by
any script in this repo; it is a dated snapshot (export/classification done
elsewhere). This script reads that CSV and, for each issue URL, fetches the
full issue via GitHub API and saves title + body + metadata under
resources/github_issues/{issue_number}.json.

Usage:
  uv run python scripts/resources/fetch_github_issues_content.py [--csv PATH] [--out-dir DIR] [--limit N] [--skip-existing]
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
from pathlib import Path

import httpx

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_OUT_DIR = REPO_ROOT / "resources" / "github_issues"
GITHUB_API_BASE = "https://api.github.com"
# Unauthenticated: 60 req/h. With GITHUB_TOKEN: 5000/h.
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
REQUEST_DELAY_NO_TOKEN = 1.2  # seconds between requests when no token


def parse_issue_url(url: str) -> tuple[str, str, int] | None:
    """Return (owner, repo, issue_number) or None. Supports .../issues/123 or .../issues/123/."""
    if not url or not url.strip():
        return None
    m = re.match(
        r"https?://(?:www\.)?github\.com/([^/]+)/([^/]+)/issues/(\d+)/?",
        url.strip(),
        re.IGNORECASE,
    )
    if not m:
        return None
    return m.group(1), m.group(2), int(m.group(3))


def fetch_issue(owner: str, repo: str, number: int, client: httpx.Client) -> dict | None:
    """GET /repos/{owner}/{repo}/issues/{number}. Returns parsed JSON or None on error."""
    url = f"{GITHUB_API_BASE}/repos/{owner}/{repo}/issues/{number}"
    headers = {"Accept": "application/vnd.github.v3+json"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    try:
        r = client.get(url, headers=headers, timeout=30)
        if r.status_code == 404:
            return None
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


def build_doc(row: dict, api_data: dict | None, url: str) -> dict:
    """Build the document to save: CSV row fields + API body/title and normalized fields."""
    doc = {
        "issue_number": row.get("issue_number", ""),
        "url": url,
        "title": row.get("title", ""),
        "state": row.get("state", ""),
        "user": row.get("user", ""),
        "created_at": row.get("created_at", ""),
        "category": row.get("category", ""),
        "malicious_entities": row.get("malicious_entities", ""),
    }
    if api_data:
        doc["title"] = api_data.get("title") or doc["title"]
        doc["body"] = api_data.get("body") or ""
        doc["state"] = api_data.get("state") or doc["state"]
        doc["user"] = (api_data.get("user") or {}).get("login") or doc["user"]
        doc["created_at"] = api_data.get("created_at") or doc["created_at"]
        doc["updated_at"] = api_data.get("updated_at") or ""
        doc["closed_at"] = api_data.get("closed_at") or ""
        doc["labels"] = [lb.get("name") for lb in (api_data.get("labels") or [])]
        doc["html_url"] = api_data.get("html_url") or url
    else:
        doc["body"] = ""
        doc["updated_at"] = ""
        doc["closed_at"] = ""
        doc["labels"] = []
        doc["html_url"] = url
    return doc


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fetch GitHub Issue content for rows in clawhub-issues-classified CSV and save to resources/github_issues/"
    )
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Input classified CSV path")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR, help="Output directory for JSON files")
    parser.add_argument("--limit", type=int, default=None, help="Max number of issues to fetch (default: all)")
    parser.add_argument("--skip-existing", action="store_true", help="Skip issues that already have a JSON file")
    args = parser.parse_args()

    if not args.csv.exists():
        print(f"Input CSV not found: {args.csv}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []
    with open(args.csv, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    # Collect (issue_number, url, row) for each row with a valid issue URL
    to_fetch: list[tuple[str, str, dict]] = []
    for row in rows:
        url = (row.get("url") or "").strip()
        parsed = parse_issue_url(url)
        if not parsed:
            continue
        owner, repo, num = parsed
        issue_key = str(num)
        if args.skip_existing and (args.out_dir / f"{issue_key}.json").exists():
            continue
        to_fetch.append((issue_key, url, row))

    if args.limit is not None:
        to_fetch = to_fetch[: args.limit]

    if not to_fetch:
        print("No issues to fetch (or all skipped).")
        return 0

    delay = 0.0 if GITHUB_TOKEN else REQUEST_DELAY_NO_TOKEN
    fetched = 0
    failed = 0
    with httpx.Client() as client:
        for issue_key, url, row in to_fetch:
            parsed = parse_issue_url(url)
            if not parsed:
                failed += 1
                continue
            owner, repo, num = parsed
            api_data = fetch_issue(owner, repo, num, client)
            doc = build_doc(row, api_data, url)
            out_path = args.out_dir / f"{issue_key}.json"
            try:
                with open(out_path, "w", encoding="utf-8") as out:
                    json.dump(doc, out, ensure_ascii=False, indent=2)
                fetched += 1
            except Exception as e:
                print(f"Write error {out_path}: {e}", file=sys.stderr)
                failed += 1
            if delay > 0:
                time.sleep(delay)

    print(f"Wrote {fetched} issues to {args.out_dir} (failed: {failed}).")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
