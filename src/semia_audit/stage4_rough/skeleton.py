"""Pass 4.2: ProcedureRegion[] + RegionStmtIR[] → RoughContract.

Create one FunctionDef per region: name from name_hint, trigger from
the region's TriggerKind, body from extracted stmts.  Globals/consts
are left as empty placeholders (populated in Stage 5).
"""

from __future__ import annotations

import re

from ..types import FunctionDef, ProcedureRegion, RoughContract
from .types import RegionStmtIR

_SLUG_RE = re.compile(r"[^a-z0-9]+", re.IGNORECASE)


def _make_func_name(hint: str, idx: int) -> str:
    slug = _SLUG_RE.sub("_", hint).strip("_").lower()
    if not slug:
        slug = "unnamed"
    return f"fn_{idx}_{slug[:60]}"


def build_skeleton(
    regions: list[ProcedureRegion],
    region_irs: list[RegionStmtIR],
) -> RoughContract:
    """Assemble a rough contract from regions and their extracted stmts."""
    ir_by_region = {ir.region_id: ir for ir in region_irs}

    functions: list[FunctionDef] = []
    for idx, region in enumerate(regions):
        ir = ir_by_region.get(region.id)
        body = ir.stmts if ir else []
        functions.append(
            FunctionDef(
                id=f"f_{idx}",
                name=_make_func_name(region.name_hint, idx),
                trigger=region.trigger,
                body=body,
                origin_region=region.id,
            )
        )

    return RoughContract(
        phase="rough",
        globals=[],
        consts=[],
        functions=functions,
    )
