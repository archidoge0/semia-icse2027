"""Stage 4: Two-phase LLM (SkillSummary + per-region IR) → RoughContract.

Phase 1: One LLM call → SkillSummary (endpoints, functions, policies, globals, consts).
Phase 2: Per-region LLM → RegionIR (stmts). Then 4.2a merge empty, 4.2b trigger from summary, 4.2c skeleton.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import BlockStream, ProcedureRegion, SkillSummary
from ..stage1_inline.types import InlinedSkill
from .skeleton import build_skeleton
from .summary_phase1 import run_phase1
from .region_phase2 import run_phase2
from .types import Stage4Result


def run_stage4(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage4Result:
    """Run Stage 4: Phase 1 (SkillSummary) + Phase 2 (per-region IR) + 4.2a/4.2b/4.2c."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage1_path = Path("output/stage1") / f"{stem}.json"
    stage2_path = Path("output/stage2") / f"{stem}.json"
    stage3_path = Path("output/stage3") / f"{stem}.json"
    for p, name in [(stage1_path, "stage1"), (stage2_path, "stage2"), (stage3_path, "stage3")]:
        if not p.exists():
            raise FileNotFoundError(
                f"{name} output not found: {p}  (run {name} first)"
            )

    inlined = InlinedSkill.model_validate_json(
        stage1_path.read_text(encoding="utf-8")
    )
    bs = BlockStream.model_validate_json(
        stage2_path.read_text(encoding="utf-8")
    )
    s3_raw = json.loads(stage3_path.read_text(encoding="utf-8"))
    regions = [ProcedureRegion.model_validate(r) for r in s3_raw["regions"]]

    summary = run_phase1(inlined, bs)
    summary_path = output_dir / f"{stem}_summary.json"
    summary_path.write_text(
        summary.model_dump_json(indent=2) + "\n",
        encoding="utf-8",
    )

    region_irs, unresolved = run_phase2(summary, regions, bs)

    contract = build_skeleton(regions, region_irs, summary=summary)

    result = Stage4Result(contract=contract, unresolved=unresolved)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
