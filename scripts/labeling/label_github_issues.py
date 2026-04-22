#!/usr/bin/env python3
"""Generate binary GitHub-issues benchmark rows from classified issues.

Reads:
- resources/clawhub-issues-classified-2026_02_26.csv
- resources/github_issues/{issue_number}.json

Writes:
- output/benchmark_github_issues.csv  (skill_id, github_issue_url, is_malicious)
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CLASSIFIED_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_OUTPUT_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"

OUTPUT_COLUMNS = [
    "skill_id",
    "github_issue_url",
    "is_malicious",
]

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from github_issue_rules import (
    expand_issue_skills,
    load_actor_index,
    load_issue_doc,
)


def load_scope(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build binary GitHub-issues benchmark rows")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CLASSIFIED_CSV, help="Input classified CSV path")
    parser.add_argument("--issues-dir", type=Path, default=DEFAULT_ISSUES_DIR, help="Fetched issue JSON directory")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--scope", type=Path, default=DEFAULT_SCOPE, help="GitHub-issues scope file path")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT_CSV, help="Output CSV path")
    args = parser.parse_args()

    index = load_actor_index(args.skills_dir)
    scope_skill_ids = load_scope(args.scope)
    scope_filter = set(scope_skill_ids)
    aggregated: dict[str, str] = {}

    with open(args.csv, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if (row.get("category") or "").strip() != "genuine_malicious_report":
                continue
            issue_doc = load_issue_doc(row, args.issues_dir)
            skill_ids = expand_issue_skills(row, issue_doc, index)
            if scope_filter:
                skill_ids = [sid for sid in skill_ids if sid in scope_filter]
            if not skill_ids:
                continue

            for sid in skill_ids:
                if sid not in aggregated and issue_doc["url"]:
                    aggregated[sid] = issue_doc["url"]

    ordered_skill_ids = scope_skill_ids if scope_skill_ids else sorted(aggregated)
    rows_out: list[dict[str, str]] = []
    for sid in ordered_skill_ids:
        if sid not in aggregated:
            continue
        rows_out.append({
            "skill_id": sid,
            "github_issue_url": aggregated[sid],
            "is_malicious": "true",
        })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} malicious rows -> {args.out}")


if __name__ == "__main__":
    main()
