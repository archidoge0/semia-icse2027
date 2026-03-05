"""Stage 7: Gate reasoning / insertion.

Map policies to gates and attach them to the canonical contract,
producing a GatedContract with function entry/exit and call-site gates.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import CanonicalContract, PolicyIR
from .map_gates import map_gates
from .place import place_gates
from .types import Stage7Result


def run_stage7(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage7Result:
    """Run all Stage 7 passes for a single skill and write the result."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage5_path = Path("output/stage5") / f"{stem}.json"
    stage6_path = Path("output/stage6") / f"{stem}.json"
    if not stage5_path.exists():
        raise FileNotFoundError(
            f"Stage 5 output not found: {stage5_path}  (run stage 5 first)"
        )
    if not stage6_path.exists():
        raise FileNotFoundError(
            f"Stage 6 output not found: {stage6_path}  (run stage 6 first)"
        )

    s5_raw = json.loads(stage5_path.read_text(encoding="utf-8"))
    contract = CanonicalContract.model_validate(s5_raw["contract"])

    s6_raw = json.loads(stage6_path.read_text(encoding="utf-8"))
    policies = [PolicyIR.model_validate(p) for p in s6_raw["policies"]]

    # Pass 7.1 — map policies to gates
    gates, unresolved = map_gates(policies)

    # Pass 7.2 — place gates on contract
    gated = place_gates(contract, policies, gates)

    result = Stage7Result(contract=gated, unresolved=unresolved)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
