"""Stage 5: RoughContract + SkillSummary → CanonicalContract.

Three normalization passes: (1) symbol resolution (globals/consts from SkillSummary),
(2) intrinsic rewrite from SkillSummary.canonical_endpoints, (3) control normalization.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import CanonicalContract, RoughContract, SkillSummary
from .control import normalize_control
from .intrinsics import normalize_intrinsics
from .resolve import resolve_symbols
from .types import Stage5Result


def run_stage5(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage5Result:
    """Run all Stage 5 passes using RoughContract and SkillSummary."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage4_path = Path("output/stage4") / f"{stem}.json"
    stage4_summary_path = Path("output/stage4") / f"{stem}_summary.json"
    if not stage4_path.exists():
        raise FileNotFoundError(
            f"Stage 4 output not found: {stage4_path}  (run stage 4 first)"
        )
    if not stage4_summary_path.exists():
        raise FileNotFoundError(
            f"Stage 4 summary not found: {stage4_summary_path}  (run stage 4 first)"
        )

    s4_raw = json.loads(stage4_path.read_text(encoding="utf-8"))
    rough = RoughContract.model_validate(s4_raw["contract"])
    summary = SkillSummary.model_validate_json(
        stage4_summary_path.read_text(encoding="utf-8")
    )

    all_unresolved = []

    # Pass 5.1 — symbol resolution (globals/consts from SkillSummary + SAssign)
    globals_out, consts_out, functions, unr1 = resolve_symbols(rough, summary)
    all_unresolved.extend(unr1)

    # Pass 5.2 — intrinsic rewrite from SkillSummary.canonical_endpoints
    functions, unr2 = normalize_intrinsics(functions, summary)
    all_unresolved.extend(unr2)

    # Pass 5.3 — control normalization
    functions, unr3 = normalize_control(functions)
    all_unresolved.extend(unr3)

    contract = CanonicalContract(
        phase="canonical",
        globals=globals_out,
        consts=consts_out,
        functions=functions,
    )

    result = Stage5Result(contract=contract, unresolved=all_unresolved)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
