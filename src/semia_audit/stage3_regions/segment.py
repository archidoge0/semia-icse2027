"""Pass 3.1: BlockStream → ProcedureRegion[] + unresolved[].

Pure structural segmentation — analogous to basic-block identification
in a compiler.  Partitions the linear block stream into contiguous
regions by recognizing heading-based boundary markers (L1/L2 headings).

This pass is fully deterministic and performs NO semantic classification.
Trigger classification (on_heartbeat, on_message, etc.) is deferred to
Stage 4, which has access to extracted stmts and can make better-informed
decisions.
"""

from __future__ import annotations

from ..types import (
    BlockRange,
    BlockStream,
    Origin,
    ProcedureRegion,
)
from .types import Stage3Result, UnresolvedBlock

_REGION_HEADING_MAX_LEVEL = 2


def segment(bs: BlockStream) -> Stage3Result:
    """Partition *bs* into procedure regions based on L1/L2 headings.

    Every L1 or L2 heading starts a new region; the region extends until
    the next L1/L2 heading (or end of stream).  Blocks before the first
    such heading form a preamble region (id=__preamble__, anchor_heading_id=None).
    PRD §3.6.

    Trigger is set to ``"unknown"`` for all regions — classification is
    deferred to Stage 4 Phase 1.
    """

    regions: list[ProcedureRegion] = []
    unresolved: list[UnresolvedBlock] = []

    preamble_blocks: list[str] = []
    preamble_start: int | None = None

    current_region_blocks: list[str] = []
    current_region_start: int | None = None
    current_name: str = ""
    current_origin_id: str = ""
    current_origin_span = None
    current_anchor_heading_id: str | None = None
    region_counter = 0

    def _flush_preamble(end_index: int) -> None:
        if not preamble_blocks:
            return
        regions.append(
            ProcedureRegion(
                id="__preamble__",
                trigger="unknown",
                name_hint="preamble",
                range=BlockRange(
                    start_index=preamble_start,  # type: ignore[arg-type]
                    end_index=end_index,
                ),
                block_ids=list(preamble_blocks),
                blocks=[bs.blocks[bid] for bid in preamble_blocks],
                origin=Origin(block_id=preamble_blocks[0], span=None),
                anchor_heading_id=None,
            )
        )

    def _flush_region(end_index: int) -> None:
        nonlocal region_counter
        if not current_region_blocks:
            return
        regions.append(
            ProcedureRegion(
                id=f"r_{region_counter}",
                trigger="unknown",
                name_hint=current_name,
                range=BlockRange(
                    start_index=current_region_start,  # type: ignore[arg-type]
                    end_index=end_index,
                ),
                block_ids=list(current_region_blocks),
                blocks=[bs.blocks[bid] for bid in current_region_blocks],
                origin=Origin(
                    block_id=current_origin_id,
                    span=current_origin_span,
                ),
                anchor_heading_id=current_anchor_heading_id,
            )
        )
        region_counter += 1

    for item in bs.stream:
        block = bs.blocks[item.block_id]
        is_region_heading = (
            block.kind == "heading"
            and block.attrs.get("level", 99) <= _REGION_HEADING_MAX_LEVEL
        )

        if is_region_heading:
            if preamble_start is not None and current_region_start is None:
                _flush_preamble(item.index - 1)
                preamble_blocks = []
                preamble_start = None
            elif current_region_start is not None:
                _flush_region(item.index - 1)
            heading_id = block.attrs.get("heading_id", "")
            current_region_blocks = [block.id]
            current_region_start = item.index
            current_name = block.content or ""
            current_origin_id = block.id
            current_origin_span = block.span
            current_anchor_heading_id = heading_id if heading_id else None
        elif current_region_start is not None:
            current_region_blocks.append(block.id)
        else:
            if preamble_start is None:
                preamble_start = item.index
            preamble_blocks.append(block.id)

    if preamble_blocks:
        _flush_preamble(len(bs.stream) - 1)
    _flush_region(len(bs.stream) - 1)

    # ------------------------------------------------------------------
    # Postcondition checks
    # ------------------------------------------------------------------
    all_stream_ids = {item.block_id for item in bs.stream}
    region_ids = set()
    for r in regions:
        assert len(r.block_ids) >= 1, f"Region {r.id} has no blocks"
        for bid in r.block_ids:
            assert bid not in region_ids, f"Block {bid} in multiple regions"
            region_ids.add(bid)
    assert region_ids == all_stream_ids, (
        f"Block accounting: {len(region_ids)} in regions != {len(all_stream_ids)} total"
    )

    return Stage3Result(regions=regions, unresolved=unresolved)
