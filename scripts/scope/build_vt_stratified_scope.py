#!/usr/bin/env python3
"""Build a stratified 5% sample scope from the vt_dataset Stage 1 outputs.

Stratification by total_units (semantic units count):
  Tier 1: bottom 33%  (0 – p33)
  Tier 2: middle 33%  (p33+1 – p67)
  Tier 3: top 33%     (p67+1 – max)

5% sampled randomly (fixed seed) from each tier.

Output: scope/vt_stratified_sample.scope
"""

from __future__ import annotations

import json
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
STAGE_DIR = REPO_ROOT / "output" / "stages" / "vt_dataset"
OUT_SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"

SAMPLE_RATE = 0.05
SEED = 42


def main() -> None:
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

    selected = sample(tier1) + sample(tier2) + sample(tier3)
    selected.sort()

    OUT_SCOPE.write_text("\n".join(selected) + "\n")
    print(f"Tier1 (0-{p33}):      {len(tier1):5d} skills  →  {int(len(tier1)*SAMPLE_RATE):3d} sampled")
    print(f"Tier2 ({p33+1}-{p67}): {len(tier2):5d} skills  →  {int(len(tier2)*SAMPLE_RATE):3d} sampled")
    print(f"Tier3 ({p67+1}+):     {len(tier3):5d} skills  →  {int(len(tier3)*SAMPLE_RATE):3d} sampled")
    print(f"Total: {len(selected)} skills → {OUT_SCOPE}")


if __name__ == "__main__":
    main()
