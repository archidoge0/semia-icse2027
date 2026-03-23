#!/usr/bin/env python3
"""Regenerate scope/dev_mini_dataset.scope — curated 10-skill mini dataset.

Selection criteria (10 skills total, deduplicated):
  1. Fixed: ``4ormund/clawnads``                                     (1)
  2. GitHub-issue-linked: 2 skills from ``scope/github_issues.scope``
     intersected with all-skills inventory                           (2)
  3. Complexity-stratified: 2 per bucket from [0,30%), [30%,60%),
     [60%,100%] ranked by SKILL.md char count                       (6)
  4. Has Python script: 1 skill whose directory contains ≥1 ``.py`` (1)

Each step excludes already-selected skills so the final set has exactly
10 unique entries.  A single ``random.Random(42)`` drives all draws.

Usage:
  uv run python scripts/scope/build_dev_mini_dataset_scope.py [--seed 42]
"""

from __future__ import annotations

import argparse
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_GITHUB_ISSUES_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
SKILLS_ROOT = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUT = REPO_ROOT / "scope" / "dev_mini_dataset.scope"
DEFAULT_SEED = 42

FIXED_SKILLS: list[str] = ["4ormund/clawnads"]


def load_scope_skill_ids(path: Path) -> list[str]:
    ids: list[str] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            sid = line.strip()
            if sid and "/" in sid:
                ids.append(sid)
    return ids


def skill_md_char_count(skill_id: str) -> int:
    owner, _, slug = skill_id.partition("/")
    skill_md = SKILLS_ROOT / owner / slug / "SKILL.md"
    if not skill_md.exists():
        return 0
    raw = skill_md.read_bytes()
    try:
        return len(raw.decode("utf-8"))
    except UnicodeDecodeError:
        return len(raw.decode("utf-8", errors="replace"))


def stratify_by_skill_md_chars(
    skill_ids: list[str],
) -> tuple[list[str], list[str], list[str]]:
    ranked = sorted(skill_ids, key=lambda sid: (skill_md_char_count(sid), sid))
    n = len(ranked)
    cut1 = round(0.30 * n)
    cut2 = round(0.60 * n)
    return ranked[:cut1], ranked[cut1:cut2], ranked[cut2:]


def has_python_files(skill_id: str) -> bool:
    owner, _, slug = skill_id.partition("/")
    skill_dir = SKILLS_ROOT / owner / slug
    return any(skill_dir.rglob("*.py"))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build scope/dev_mini_dataset.scope (10-skill curated set)",
    )
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument(
        "--github-issues-scope",
        type=Path,
        default=DEFAULT_GITHUB_ISSUES_SCOPE,
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    if not args.all_skills_scope.exists():
        raise SystemExit(
            f"Missing all-skills scope: {args.all_skills_scope} "
            "(run scripts/scope/build_all_skills_scope.py first)"
        )
    if not args.github_issues_scope.exists():
        raise SystemExit(f"Missing GitHub issues scope: {args.github_issues_scope}")

    ordered = load_scope_skill_ids(args.all_skills_scope)
    inventory = set(ordered)
    rng = random.Random(args.seed)

    selected: set[str] = set()
    labels: dict[str, str] = {}

    # --- 1. Fixed picks ---
    for sid in FIXED_SKILLS:
        if sid not in inventory:
            raise SystemExit(f"Fixed skill {sid!r} not found in inventory")
        selected.add(sid)
        labels[sid] = "fixed"

    # --- 2. GitHub-issue-linked picks (2) ---
    issue_ids = load_scope_skill_ids(args.github_issues_scope)
    issue_candidates = [s for s in issue_ids if s in inventory and s not in selected]
    gh_picks = rng.sample(issue_candidates, min(2, len(issue_candidates)))
    for sid in gh_picks:
        selected.add(sid)
        labels[sid] = "github-issue"

    # --- 3. Complexity-stratified picks (2 per bucket) ---
    low, mid, high = stratify_by_skill_md_chars(ordered)
    for bucket_name, bucket in [("low-complexity", low), ("mid-complexity", mid), ("high-complexity", high)]:
        available = [s for s in bucket if s not in selected]
        picks = rng.sample(available, min(2, len(available)))
        for sid in picks:
            selected.add(sid)
            labels[sid] = bucket_name

    # --- 4. Has-python-script pick (1) ---
    py_candidates = [s for s in ordered if s not in selected and has_python_files(s)]
    if not py_candidates:
        raise SystemExit("No skill with .py files available after prior picks")
    py_pick = rng.sample(py_candidates, 1)[0]
    selected.add(py_pick)
    labels[py_pick] = "has-python"

    # --- Write ---
    combined = sorted(selected)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(combined) + "\n", encoding="utf-8")

    print(f"Wrote {len(combined)} skills -> {args.out}")
    print(f"  inventory: {len(ordered)} | issue candidates: {len(issue_candidates)}")
    print(f"  complexity buckets: {len(low)}/{len(mid)}/{len(high)}")
    print()
    for sid in combined:
        print(f"  [{labels[sid]}]  {sid}")


if __name__ == "__main__":
    main()
