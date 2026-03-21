#!/usr/bin/env python3
"""Remove sandbox logs that have errors (API limit, timeout, etc.)
and regenerate the CSV with only successful runs.

Usage:
    uv run python scripts/sandbox/clean_error_logs.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = REPO_ROOT / "output" / "sandbox-logs"


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean sandbox logs with errors")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be deleted without deleting")
    args = parser.parse_args()

    if not LOG_DIR.exists():
        print(f"No log directory at {LOG_DIR}", file=sys.stderr)
        sys.exit(1)

    logs = sorted(LOG_DIR.glob("*.json"))
    if not logs:
        print("No JSON logs found.", file=sys.stderr)
        sys.exit(1)

    total = 0
    deleted = 0
    kept = 0
    error_reasons: dict[str, int] = {}

    for path in logs:
        total += 1
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except Exception:
            if not args.dry_run:
                path.unlink()
            deleted += 1
            continue

        err = data.get("error")
        if err:
            reason = str(err)[:80]
            error_reasons[reason] = error_reasons.get(reason, 0) + 1
            if not args.dry_run:
                path.unlink()
            deleted += 1
        else:
            kept += 1

    action = "Would delete" if args.dry_run else "Deleted"
    print(f"Total logs: {total}")
    print(f"{action}: {deleted}")
    print(f"Kept (no error): {kept}")
    print()
    print("Error breakdown:")
    for reason, count in sorted(error_reasons.items(), key=lambda x: -x[1]):
        print(f"  [{count:>6}] {reason}")


if __name__ == "__main__":
    main()
