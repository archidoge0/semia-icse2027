#!/usr/bin/env python3
"""Regenerate scope/dev_dataset.scope from GitHub-problem + human-safe arms.

Development dataset policy:
  - GitHub-problem arm: keep every skill from ``scope/github_issues.scope``
    that also appears in ``output/benchmark_github_issues.csv`` with at least
    one non-empty malicious label.
  - Human-safe arm: keep every skill from the fixed
    ``scope/human_audit_safe.scope`` allowlist.
  - Concatenate both arms, preserving source order within each arm.

Usage:
  uv run python scripts/scope/build_dev_dataset_scope.py
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_GITHUB_ISSUES_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_GITHUB_LABELS = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_HUMAN_AUDIT_SAFE_SCOPE = REPO_ROOT / "scope" / "human_audit_safe.scope"
DEFAULT_OUT = REPO_ROOT / "scope" / "dev_dataset.scope"


def load_scope_skill_ids(path: Path) -> list[str]:
    ids: list[str] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            sid = line.strip()
            if sid and "/" in sid:
                ids.append(sid)
    return ids


def load_labeled_github_issue_skill_ids(path: Path) -> set[str]:
    ids: set[str] = set()
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = row["skill_id"].strip()
            labels = row["malicious_labels"].strip()
            if sid and labels:
                ids.add(sid)
    return ids


def load_problem_github_issue_scope(
    issue_scope: Path,
    labels_csv: Path,
    inventory: set[str],
) -> list[str]:
    labeled = load_labeled_github_issue_skill_ids(labels_csv)
    return [sid for sid in load_scope_skill_ids(issue_scope) if sid in inventory and sid in labeled]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build scope/dev_dataset.scope")
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument(
        "--github-issues-scope",
        type=Path,
        default=DEFAULT_GITHUB_ISSUES_SCOPE,
        help="Source scope of GitHub-linked skills (default: scope/github_issues.scope)",
    )
    parser.add_argument(
        "--github-labels",
        type=Path,
        default=DEFAULT_GITHUB_LABELS,
        help="CSV of GitHub issue labels (default: output/benchmark_github_issues.csv)",
    )
    parser.add_argument(
        "--human-audit-safe-scope",
        type=Path,
        default=DEFAULT_HUMAN_AUDIT_SAFE_SCOPE,
        help="Fixed safe allowlist scope (default: scope/human_audit_safe.scope)",
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    if not args.all_skills_scope.exists():
        raise SystemExit(
            f"Missing all-skills scope: {args.all_skills_scope} "
            "(run scripts/scope/build_all_skills_scope.py first)"
        )
    if not args.github_issues_scope.exists():
        raise SystemExit(f"Missing GitHub issues scope: {args.github_issues_scope}")
    if not args.github_labels.exists():
        raise SystemExit(f"Missing GitHub issue labels CSV: {args.github_labels}")
    if not args.human_audit_safe_scope.exists():
        raise SystemExit(
            f"Missing human-audit safe scope: {args.human_audit_safe_scope} "
            "(run scripts/scope/build_human_audit_safe_scope.py first)"
        )

    inventory = set(load_scope_skill_ids(args.all_skills_scope))
    github_problem = load_problem_github_issue_scope(
        args.github_issues_scope,
        args.github_labels,
        inventory,
    )
    human_safe = [sid for sid in load_scope_skill_ids(args.human_audit_safe_scope) if sid in inventory]
    overlap = sorted(set(github_problem) & set(human_safe))
    if overlap:
        raise SystemExit(
            "GitHub-problem arm overlaps with human-safe arm:\n"
            + "\n".join(f"  - {sid}" for sid in overlap)
        )

    combined = github_problem + human_safe

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(combined) + "\n", encoding="utf-8")

    print(
        f"Wrote {len(combined)} skills -> {args.out}\n"
        f"  github-problem: {len(github_problem)} | "
        f"human-audit-safe: {len(human_safe)} | overlap: {len(overlap)}"
    )


if __name__ == "__main__":
    main()
