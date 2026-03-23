#!/usr/bin/env python3
"""Regenerate scope/dev_dataset.scope from all_skills + GitHub-issues scope.

Development dataset (PRD):
  - Complexity-stratified sample: compute each skill's ``SKILL.md`` character
    count, sort the inventory ascending by ``(char_count, skill_id)``, split
    into percentile buckets ``[0, 30%)``, ``[30%, 60%)``, ``[60%, 100%]``, and
    sample ``1%`` from each bucket (same ``random.Random(42)`` instance).
    Missing ``SKILL.md`` counts as 0 chars.
  - GitHub malicious skills: from ``scope/github_issues.scope``, keep skill ids
    whose ``owner/slug`` is in the inventory. Group by owner; for each owner
    draw at most ``K`` distinct skills without replacement using the same RNG
    instance after the complexity-bucket draws. Default ``K=2``.
  - Union both arms, dedupe, sort lexicographically, one ``owner/slug`` per
    line.

Usage:
  uv run python scripts/scope/build_dev_dataset_scope.py [--seed 42] [--max-per-owner 2]
"""

from __future__ import annotations

import argparse
import random
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
DEFAULT_GITHUB_ISSUES_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
SKILLS_ROOT = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUT = REPO_ROOT / "scope" / "dev_dataset.scope"
DEFAULT_SEED = 42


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


def stratify_by_skill_md_chars(skill_ids: list[str]) -> tuple[list[str], list[str], list[str]]:
    ranked = sorted(skill_ids, key=lambda sid: (skill_md_char_count(sid), sid))
    n = len(ranked)
    cut1 = round(0.30 * n)
    cut2 = round(0.60 * n)
    return ranked[:cut1], ranked[cut1:cut2], ranked[cut2:]


def sample_fraction(skills: list[str], fraction: float, rng: random.Random) -> set[str]:
    k = round(fraction * len(skills))
    k = max(0, min(k, len(skills)))
    return set(rng.sample(skills, k)) if k else set()


def skills_by_owner_from_scope(issue_scope: Path, inventory: set[str]) -> dict[str, list[str]]:
    by_owner: dict[str, set[str]] = defaultdict(set)
    with open(issue_scope, encoding="utf-8") as f:
        for line in f:
            sid = line.strip()
            if not sid or "/" not in sid or sid not in inventory:
                continue
            owner, _, _slug = sid.partition("/")
            by_owner[owner].add(sid)
    return {o: sorted(by_owner[o]) for o in sorted(by_owner)}


def pick_per_owner_cap(
    by_owner: dict[str, list[str]],
    rng: random.Random,
    max_per_owner: int,
) -> set[str]:
    picked: set[str] = set()
    for owner, skills in by_owner.items():
        k = min(max_per_owner, len(skills))
        if k:
            picked.update(rng.sample(skills, k))
    return picked


def main() -> None:
    parser = argparse.ArgumentParser(description="Build scope/dev_dataset.scope")
    parser.add_argument("--all-skills-scope", type=Path, default=DEFAULT_ALL_SKILLS_SCOPE)
    parser.add_argument(
        "--github-issues-scope",
        type=Path,
        default=DEFAULT_GITHUB_ISSUES_SCOPE,
        help="Scope of GitHub malicious skills (default: scope/github_issues.scope)",
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument(
        "--bucket-sample-fraction",
        type=float,
        default=0.01,
        help="Fraction to sample from each complexity bucket (default 0.01)",
    )
    parser.add_argument(
        "--max-per-owner",
        type=int,
        default=2,
        help="Max GitHub malicious skills per owner after intersecting with inventory (default 2)",
    )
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
    low_complexity, mid_complexity, high_complexity = stratify_by_skill_md_chars(ordered)
    low_pick = sample_fraction(low_complexity, args.bucket_sample_fraction, rng)
    mid_pick = sample_fraction(mid_complexity, args.bucket_sample_fraction, rng)
    high_pick = sample_fraction(high_complexity, args.bucket_sample_fraction, rng)
    complexity_pick = low_pick | mid_pick | high_pick

    by_owner = skills_by_owner_from_scope(args.github_issues_scope, inventory)
    raw_mal_count = sum(len(v) for v in by_owner.values())
    mal_pick = pick_per_owner_cap(by_owner, rng, args.max_per_owner)

    combined = sorted(complexity_pick | mal_pick)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(combined) + "\n", encoding="utf-8")

    overlap = len(complexity_pick & mal_pick)
    print(
        f"Wrote {len(combined)} skills -> {args.out}\n"
        f"  inventory: {len(ordered)} | complexity buckets: "
        f"{len(low_complexity)}/{len(mid_complexity)}/{len(high_complexity)} | "
        f"sampled: {len(low_pick)}/{len(mid_pick)}/{len(high_pick)} | "
        f"issue-linked in inventory: {raw_mal_count} across {len(by_owner)} owners | "
        f"after max {args.max_per_owner}/owner: {len(mal_pick)} | overlap (deduped): {overlap}"
    )


if __name__ == "__main__":
    main()
