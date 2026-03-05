"""Stage 4: (blocks → StmtIR) + regions → RoughContract.

Most heuristic-heavy stage.  Natural-language prose is lowered to
structured StmtIR nodes, then assembled into a rough contract skeleton
with one function per procedure region.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import BlockStream, ProcedureRegion
from .skeleton import build_skeleton
from .stmt_extract import extract_stmts
from .types import Stage4Result


def run_stage4(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage4Result:
    """Run all Stage 4 passes for a single skill and write the result."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage2_path = Path("output/stage2") / f"{stem}.json"
    stage3_path = Path("output/stage3") / f"{stem}.json"
    if not stage2_path.exists():
        raise FileNotFoundError(
            f"Stage 2 output not found: {stage2_path}  (run stage 2 first)"
        )
    if not stage3_path.exists():
        raise FileNotFoundError(
            f"Stage 3 output not found: {stage3_path}  (run stage 3 first)"
        )

    bs = BlockStream.model_validate_json(
        stage2_path.read_text(encoding="utf-8")
    )

    s3_raw = json.loads(stage3_path.read_text(encoding="utf-8"))
    regions = [ProcedureRegion.model_validate(r) for r in s3_raw["regions"]]

    # Pass 4.1 — stmt extraction
    region_irs, unresolved = extract_stmts(bs, regions)

    # Pass 4.2 — skeleton
    contract = build_skeleton(regions, region_irs)

    result = Stage4Result(contract=contract, unresolved=unresolved)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
