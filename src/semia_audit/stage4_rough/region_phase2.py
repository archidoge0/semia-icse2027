"""Stage 4 Phase 2: Per-region LLM → RegionIR (stmts) — PRD §3.7."""

from __future__ import annotations

import os

from ..types import (
    BlockStream,
    Origin,
    ProcedureRegion,
    SkillSummary,
    Stmt,
)
from .types import RegionStmtIR, UnresolvedBlock

PHASE2_SYSTEM = """You are a compiler pass extracting IR from one section of a skill document.
You have the skill summary for global context. Extract statements from THIS region's blocks only.

Rules:
1. SCall: only for endpoints whose defining_heading_id == this region's anchor_heading_id.
2. SNote ref: for endpoints defined in other sections, emit SNote("ref: METHOD /path").
3. SAssign: for variable assignments (UPPER_CASE = value).
4. SIf: for conditional instructions with EHole(hint=condition_text) as cond.
5. SNote: for prose without actionable content.
6. Each Stmt must have unique id ("s_0", "s_1", ...) and origin.block_id must be one of the block IDs listed below.
7. Every SCall MUST include endpoint={method, path} when method/path are known; otherwise endpoint=null.
8. Use only block_id values from the Blocks section for origin.block_id.
"""


def _format_blocks_for_region(
    blockstream: BlockStream,
    block_ids: list[str],
) -> str:
    """Format region blocks as text for the LLM."""
    lines: list[str] = []
    for bid in block_ids:
        block = blockstream.blocks.get(bid)
        if not block:
            continue
        content = (block.content or "").strip()
        lines.append(f"[block_id={block.id}]\n{content}")
    return "\n\n".join(lines) if lines else "(no content)"


def _patch_origins(stmts: list[Stmt], valid_block_ids: set[str]) -> None:
    """Ensure each stmt's origin.block_id is in valid_block_ids; else set to first block."""
    if not valid_block_ids:
        return
    first = next(iter(valid_block_ids))
    for stmt in stmts:
        o = getattr(stmt, "origin", None)
        if o is None:
            continue
        if getattr(o, "block_id", None) not in valid_block_ids:
            o.block_id = first  # type: ignore[attr-defined]
    return


def run_phase2_for_region(
    region: ProcedureRegion,
    summary: SkillSummary,
    blockstream: BlockStream,
    *,
    model: str | None = None,
) -> tuple[RegionStmtIR, list[UnresolvedBlock]]:
    """One LLM call for one region → RegionIR (stmts). Returns RegionStmtIR + unresolved."""
    try:
        import instructor
        from pydantic import BaseModel, Field
    except ImportError as e:
        raise ImportError(
            "Stage 4 Phase 2 requires instructor. Install with: pip install instructor openai"
        ) from e

    class RegionIR(BaseModel):
        """Phase 2 output: extracted IR for one procedure region."""

        stmts: list[Stmt] = Field(
            description="Structured statements. Only emit SCall for endpoints whose defining_heading_id matches this region's anchor_heading_id."
        )

    model = model or os.environ.get("SEMIA_AUDIT_LLM_MODEL", "openai/gpt-4o")
    client = instructor.from_provider(model)

    formatted = _format_blocks_for_region(blockstream, region.block_ids)
    user_content = f"""Skill summary:
{summary.model_dump_json(indent=2)}

Region: "{region.name_hint}" (anchor_heading_id={region.anchor_heading_id})
Blocks:
{formatted}"""

    try:
        response = client.create(
            response_model=RegionIR,
            messages=[
                {"role": "system", "content": PHASE2_SYSTEM},
                {"role": "user", "content": user_content},
            ],
            max_retries=3,
        )
    except Exception as e:
        return (
            RegionStmtIR(
                region_id=region.id,
                stmts=[],
                supporting_blocks=list(region.block_ids),
            ),
            [
                UnresolvedBlock(
                    block_id=region.block_ids[0] if region.block_ids else "",
                    region_id=region.id,
                    reason=f"Phase 2 LLM failed: {e}",
                    raw_content=formatted[:500],
                )
            ],
        )

    stmts = response.stmts
    valid_ids = set(region.block_ids)
    _patch_origins(stmts, valid_ids)

    supporting = list(region.block_ids)
    return (
        RegionStmtIR(region_id=region.id, stmts=stmts, supporting_blocks=supporting),
        [],
    )


def run_phase2(
    summary: SkillSummary,
    regions: list[ProcedureRegion],
    blockstream: BlockStream,
    *,
    model: str | None = None,
) -> tuple[list[RegionStmtIR], list[UnresolvedBlock]]:
    """Run Phase 2 for each region; return combined RegionStmtIR list and unresolved."""
    all_irs: list[RegionStmtIR] = []
    all_unresolved: list[UnresolvedBlock] = []
    n = len(regions)
    print(f"Stage 4 Phase 2: {n} regions to process...", flush=True)
    for i, region in enumerate(regions):
        name_hint = (region.name_hint or region.id)[:50]
        print(f"Stage 4 Phase 2: region {i + 1}/{n} ({name_hint})...", flush=True)
        ir, unr = run_phase2_for_region(
            region, summary, blockstream, model=model
        )
        all_irs.append(ir)
        all_unresolved.extend(unr)
        print(f"  -> {len(ir.stmts)} stmts", flush=True)
    print("Stage 4 Phase 2: all regions done.", flush=True)
    return all_irs, all_unresolved
