"""Stage 3: BlockStream → ProcedureRegion[] (region inference).

First heuristic stage.  Partitions the linear block stream into
procedure-like regions using heading-based boundary detection.
Blocks not assigned to any region are emitted as *unresolved*.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import BlockStream
from .segment import segment
from .types import Stage3Result


def run_stage3(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage3Result:
    """Run all Stage 3 passes for a single skill and write the result."""
    owner, slug = skill_id.split("/", 1)
    stage2_path = Path("output/stage2") / f"{owner}__{slug}.json"
    if not stage2_path.exists():
        raise FileNotFoundError(
            f"Stage 2 output not found: {stage2_path}  (run stage 2 first)"
        )

    bs = BlockStream.model_validate_json(
        stage2_path.read_text(encoding="utf-8")
    )

    result = segment(bs)

    out_path = output_dir / f"{owner}__{slug}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
