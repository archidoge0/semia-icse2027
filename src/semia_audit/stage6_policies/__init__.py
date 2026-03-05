"""Stage 6: Policies extraction.

Two complementary sources: (1) natural-language directives in blocks
(modal verbs + domain keywords), (2) structural implications of intrinsics
in the CanonicalContract.  Merged and scope-bound into a unified PolicyIR[].
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import BlockStream, CanonicalContract
from .from_blocks import extract_from_blocks
from .from_contract import extract_from_contract
from .merge import merge_policies
from .types import Stage6Result


def run_stage6(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Stage6Result:
    """Run all Stage 6 passes for a single skill and write the result."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage2_path = Path("output/stage2") / f"{stem}.json"
    stage5_path = Path("output/stage5") / f"{stem}.json"
    if not stage2_path.exists():
        raise FileNotFoundError(
            f"Stage 2 output not found: {stage2_path}  (run stage 2 first)"
        )
    if not stage5_path.exists():
        raise FileNotFoundError(
            f"Stage 5 output not found: {stage5_path}  (run stage 5 first)"
        )

    bs = BlockStream.model_validate_json(
        stage2_path.read_text(encoding="utf-8")
    )
    s5_raw = json.loads(stage5_path.read_text(encoding="utf-8"))
    contract = CanonicalContract.model_validate(s5_raw["contract"])

    # Pass 6.1 — extract from blocks
    text_policies, unresolved = extract_from_blocks(bs)

    # Pass 6.2 — extract from contract
    struct_policies = extract_from_contract(contract)

    # Pass 6.3 — merge & scope
    policies = merge_policies(text_policies, struct_policies, contract)

    result = Stage6Result(policies=policies, unresolved=unresolved)

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(result.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return result
