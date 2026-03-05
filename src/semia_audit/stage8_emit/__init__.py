"""Stage 8: Emit Canonical+Gated Contract.

Fully deterministic.  Serializes the GatedContract from Stage 7 to a
self-contained JSON artifact.  Validates round-trip deserialization.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import GatedContract


def run_stage8(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Serialize GatedContract to final JSON artifact with round-trip check."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage7_path = Path("output/stage7") / f"{stem}.json"
    if not stage7_path.exists():
        raise FileNotFoundError(
            f"Stage 7 output not found: {stage7_path}  (run stage 7 first)"
        )

    s7_raw = json.loads(stage7_path.read_text(encoding="utf-8"))
    contract = GatedContract.model_validate(s7_raw["contract"])

    # Serialize
    contract_json = contract.model_dump()

    # Round-trip validation
    rt = GatedContract.model_validate(contract_json)
    assert rt.phase == contract.phase
    assert len(rt.functions) == len(contract.functions)
    assert len(rt.policies) == len(contract.policies)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(contract_json, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
