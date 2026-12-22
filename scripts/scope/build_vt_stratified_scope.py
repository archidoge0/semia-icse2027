#!/usr/bin/env python3
"""Build a stratified 5% sample scope from the vt_dataset Stage 1 outputs.

Stratification by total_units (semantic units count):
  Tier 1: bottom 33%  (0 – p33)
  Tier 2: middle 33%  (p33+1 – p67)
  Tier 3: top 33%     (p67+1 – max)

5% sampled randomly (fixed seed) from each tier.
After the initial draw, replace issue-reported skills first and the 50
benign comparison skills second, preserving tier sizes and all other
selections. Exclusion scopes are applied in rounds, in the
order listed in EXCLUSION_SCOPES, each consuming the random stream after the
previous round, so adding a new exclusion scope never changes the replacements
chosen for an earlier one.

Output: scope/vt_stratified_sample.scope
"""

from __future__ import annotations

import json
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STAGE_DIR = REPO_ROOT / "output" / "stages" / "vt_dataset"
OUT_SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"
EXCLUSION_SCOPES = [
    REPO_ROOT / "scope" / "dev_dataset.scope",
    REPO_ROOT / "scope" / "dev_benign50.scope",
]

SAMPLE_RATE = 0.05
SEED = 42


def read_scope(path: Path) -> set[str]:
    return {
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }


def main() -> None:
    rounds = [read_scope(p) for p in EXCLUSION_SCOPES]
    skills: list[tuple[str, int]] = []
    for skill_dir in sorted(STAGE_DIR.iterdir()):
        f = skill_dir / "stage1_semantic_units.json"
        if not f.exists():
            continue
        d = json.loads(f.read_text())
        skills.append((d["skill_id"], d["total_units"]))

    skills.sort(key=lambda x: x[1])
    n = len(skills)
    p33 = skills[n // 3][1]
    p67 = skills[2 * n // 3][1]

    tier1 = [s for s in skills if s[1] <= p33]
    tier2 = [s for s in skills if p33 < s[1] <= p67]
    tier3 = [s for s in skills if s[1] > p67]

    rng = random.Random(SEED)

    def sample(tier: list[tuple[str, int]]) -> list[str]:
        k = max(1, int(len(tier) * SAMPLE_RATE))
        return [s[0] for s in rng.sample(tier, k)]

    tiers = [tier1, tier2, tier3]
    # Complete the original seeded draws before sampling replacements so that
    # adding exclusions does not reshuffle the other tiers.
    draws = [sample(tier) for tier in tiers]
    excluded_so_far: set[str] = set()
    for path, excluded in zip(EXCLUSION_SCOPES, rounds):
        excluded_so_far |= excluded
        for ti, (tier, draw) in enumerate(zip(tiers, draws)):
            removed = sorted(set(draw) & excluded)
            kept = [sid for sid in draw if sid not in excluded]
            drawn = set(draw)
            pool = [
                sid for sid, _ in tier
                if sid not in excluded_so_far and sid not in drawn
            ]
            if len(pool) < len(removed):
                raise ValueError("Not enough eligible skills to preserve tier size")
            replacements = rng.sample(pool, len(removed))
            draws[ti] = kept + replacements
            for old, new in zip(removed, replacements):
                print(f"[{path.name}] Replaced tier{ti+1} skill: {old} -> {new}")
    selected = sorted(sid for draw in draws for sid in draw)
    assert not set(selected) & excluded_so_far

    OUT_SCOPE.write_text("\n".join(selected) + "\n")
    print(f"Tier1 (0-{p33}):      {len(tier1):5d} skills  →  {int(len(tier1)*SAMPLE_RATE):3d} sampled")
    print(f"Tier2 ({p33+1}-{p67}): {len(tier2):5d} skills  →  {int(len(tier2)*SAMPLE_RATE):3d} sampled")
    print(f"Tier3 ({p67+1}+):     {len(tier3):5d} skills  →  {int(len(tier3)*SAMPLE_RATE):3d} sampled")
    print(f"Total: {len(selected)} skills → {OUT_SCOPE}")


if __name__ == "__main__":
    main()
