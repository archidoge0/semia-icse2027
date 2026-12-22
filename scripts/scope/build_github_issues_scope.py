#!/usr/bin/env python3
"""Build a full GitHub-issues scope from classified malicious reports.

Inputs:
- resources/clawhub-issues-classified-2026_02_26.csv
- resources/github_issues/{issue_number}.json
- resources/skills/skills/

Output:
- scope/github_issues.scope

The scope is the union of skills explicitly referenced in genuine malicious reports
(via malicious_entities field, owner/slug patterns, clawhub URLs, slug-by-actor
pairs, and bare slug matches in issue title/body).
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = REPO_ROOT / "resources" / "clawhub-issues-classified-2026_02_26.csv"
DEFAULT_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_REVIEW = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_OUT = REPO_ROOT / "scope" / "github_issues.scope"

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from github_issue_rules import expand_issue_skills, load_actor_index, load_issue_doc


def load_curated_scope(review_path: Path, skills_dir: Path, classified_csv: Path) -> list[str]:
    if not review_path.exists():
        return []

    valid_issue_numbers = {
        row["issue_number"]
        for row in csv.DictReader(classified_csv.open())
        if (row.get("category") or "").strip() == "genuine_malicious_report"
    }

    selected: list[str] = []
    seen: set[str] = set()
    with review_path.open() as fh:
        for row in csv.DictReader(fh):
            issue_number = (row.get("issue_number") or "").strip()
            if not issue_number:
                issue_number = row.get("github_issue_url", "").rstrip("/").split("/")[-1]
            skill_id = (row.get("skill_id") or "").strip()
            if not issue_number or issue_number not in valid_issue_numbers:
                raise SystemExit(f"Curated review row has invalid issue_number: {issue_number or '<empty>'}")
            if not skill_id:
                raise SystemExit("Curated review row missing skill_id")
            owner, _, slug = skill_id.partition("/")
            if not owner or not slug or not (skills_dir / owner / slug).is_dir():
                raise SystemExit(f"Curated review row points to missing skill directory: {skill_id}")
            if skill_id not in seen:
                selected.append(skill_id)
                seen.add(skill_id)
    return selected


def main() -> None:
    parser = argparse.ArgumentParser(description="Build full GitHub-issues scope from genuine malicious reports")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Input CSV path")
    parser.add_argument("--issues-dir", type=Path, default=DEFAULT_ISSUES_DIR, help="Fetched issue JSON directory")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--review", type=Path, default=DEFAULT_REVIEW, help="Optional curated review CSV")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output scope file path")
    args = parser.parse_args()

    curated = load_curated_scope(args.review, args.skills_dir, args.csv)
    if curated:
        merged: set[str] = set(curated)
        if args.out.exists():
            for line in args.out.read_text(encoding="utf-8").splitlines():
                skill_id = line.strip()
                if not skill_id:
                    continue
                owner, _, slug = skill_id.partition("/")
                if owner and slug and (args.skills_dir / owner / slug).is_dir():
                    merged.add(skill_id)
        ordered = sorted(merged)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text("\n".join(ordered) + "\n", encoding="utf-8")
        print(f"Wrote {len(ordered)} skills -> {args.out}")
        return

    index = load_actor_index(args.skills_dir)
    selected: set[str] = set()

    with open(args.csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if (row.get("category") or "").strip() != "genuine_malicious_report":
                continue
            issue_doc = load_issue_doc(row, args.issues_dir)
            selected.update(expand_issue_skills(row, issue_doc, index))

    ordered = sorted(selected)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(ordered) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} skills -> {args.out}")


if __name__ == "__main__":
    main()
