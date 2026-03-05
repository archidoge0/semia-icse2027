#!/usr/bin/env python3
"""Build scope file from benchmark_github_issues.csv with at most N skills per author (random sample).

Usage:
  uv run python scripts/build_github_issues_scope.py [--max-per-author 5] [--out scope/github_issues_max5_per_author.scope] [--seed 42]
"""

from __future__ import annotations

import argparse
import csv
import random
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CSV = REPO_ROOT / "resources" / "benchmark_github_issues.csv"
DEFAULT_OUT = REPO_ROOT / "scope" / "github_issues_max5_per_author.scope"
DEFAULT_SEED = 42


def main() -> None:
    parser = argparse.ArgumentParser(description="Sample scope from GitHub issues CSV (max N skills per author)")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Input CSV path")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output scope file path")
    parser.add_argument("--max-per-author", type=int, default=5, help="Max skills per author (default: 5)")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED, help="Random seed for reproducibility (default: 42)")
    args = parser.parse_args()

    rng = random.Random(args.seed)

    by_author: dict[str, list[str]] = defaultdict(list)
    with open(args.csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid or "/" not in sid:
                continue
            author = sid.split("/", 1)[0]
            by_author[author].append(sid)

    selected = []
    for author in sorted(by_author.keys()):
        skills = by_author[author]
        n = min(len(skills), args.max_per_author)
        selected.extend(rng.sample(skills, n))
    selected.sort()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(selected) + "\n", encoding="utf-8")
    print(f"Wrote {len(selected)} skills ({len(by_author)} authors, max {args.max_per_author} per author) -> {args.out}")


if __name__ == "__main__":
    main()
