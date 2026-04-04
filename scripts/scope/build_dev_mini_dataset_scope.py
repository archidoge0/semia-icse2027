#!/usr/bin/env python3
"""Regenerate scope/dev_mini_dataset.scope from problem + safe arms.

Mini dataset policy:
  - sample 5 skills from the GitHub-problem arm
  - sample 5 skills from the fixed human-safe arm
  - use a single deterministic ``random.Random(seed)``

Usage:
  uv run python scripts/scope/build_dev_mini_dataset_scope.py [--seed 42]
"""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_GITHUB_ISSUES_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_GITHUB_LABELS = REPO_ROOT / "output" / "benchmark_github_issues.csv"
DEFAULT_HUMAN_AUDIT_SAFE_SCOPE = REPO_ROOT / "scope" / "human_audit_safe.scope"
DEFAULT_OUT = REPO_ROOT / "scope" / "dev_mini_dataset.scope"
DEFAULT_SEED = 42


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


def sample_preserving_source_order(
    skills: list[str],
    k: int,
    rng: random.Random,
) -> list[str]:
    if k > len(skills):
        raise SystemExit(f"Requested {k} picks from a pool of only {len(skills)} skills")
    chosen = set(rng.sample(skills, k))
    return [sid for sid in skills if sid in chosen]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build scope/dev_mini_dataset.scope (5 GitHub-problem + 5 human-safe)",
    )
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument(
        "--github-issues-scope",
        type=Path,
        default=DEFAULT_GITHUB_ISSUES_SCOPE,
    )
    parser.add_argument(
        "--github-labels",
        type=Path,
        default=DEFAULT_GITHUB_LABELS,
    )
    parser.add_argument(
        "--human-audit-safe-scope",
        type=Path,
        default=DEFAULT_HUMAN_AUDIT_SAFE_SCOPE,
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--github-count", type=int, default=5)
    parser.add_argument("--safe-count", type=int, default=5)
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
    rng = random.Random(args.seed)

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

    github_pick = sample_preserving_source_order(github_problem, args.github_count, rng)
    safe_pick = sample_preserving_source_order(human_safe, args.safe_count, rng)
    combined = github_pick + safe_pick

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(combined) + "\n", encoding="utf-8")

    print(f"Wrote {len(combined)} skills -> {args.out}")
    print(f"  github-problem pool: {len(github_problem)} | picked: {len(github_pick)}")
    print(f"  human-audit-safe pool: {len(human_safe)} | picked: {len(safe_pick)}")
    print()
    for sid in github_pick:
        print(f"  [github-problem]    {sid}")
    for sid in safe_pick:
        print(f"  [human-audit-safe] {sid}")


if __name__ == "__main__":
    main()
