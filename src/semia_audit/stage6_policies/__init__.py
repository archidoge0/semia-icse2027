"""Stage 6: Policies extraction.

Pass 6.1: PolicyIR from SkillSummary.policies (PRD §3.9).
Pass 6.2: Structural policies from CanonicalContract intrinsics.
Pass 6.3: Scope binding (no dedup — preserve contradictory policies).
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import CanonicalContract, SkillSummary
from .from_summary import policies_from_summary
from .from_contract import extract_from_contract
from .merge import merge_policies
from .types import Stage6Result


def run_stage6(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage6Result:
    """Run Stage 6: 6.1 from SkillSummary, 6.2 structural, 6.3 scope binding."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage4_summary_path = Path("output/stage4") / f"{stem}_summary.json"
    stage5_path = Path("output/stage5") / f"{stem}.json"
    if not stage4_summary_path.exists():
        raise FileNotFoundError(
            f"Stage 4 summary not found: {stage4_summary_path}  (run stage 4 first)"
        )
    if not stage5_path.exists():
        raise FileNotFoundError(
            f"Stage 5 output not found: {stage5_path}  (run stage 5 first)"
        )

    summary = SkillSummary.model_validate_json(
        stage4_summary_path.read_text(encoding="utf-8")
    )
    s5_raw = json.loads(stage5_path.read_text(encoding="utf-8"))
    contract = CanonicalContract.model_validate(s5_raw["contract"])

    # Pass 6.1 — from SkillSummary.policies
    summary_policies = policies_from_summary(summary, contract)

    # Pass 6.2 — structural from contract
    struct_policies = extract_from_contract(contract)

    # Pass 6.3 — merge & scope (preserve all; assign IDs)
    policies = merge_policies(summary_policies, struct_policies, contract)

    result = Stage6Result(policies=policies, unresolved=[])

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
