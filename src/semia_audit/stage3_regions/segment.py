"""Pass 3.1: BlockStream → ProcedureRegion[] + unresolved[].

Analogous to basic-block identification in a compiler: partition a linear
block stream into procedure-like regions by recognizing heading-based
boundary markers.  All L1/L2 headings act as region boundaries.  Blocks
before the first boundary heading are emitted as unresolved (preamble).
"""

from __future__ import annotations

import re

from ..types import (
    BlockRange,
    BlockStream,
    Origin,
    ProcedureRegion,
    TriggerKind,
)
from .types import Stage3Result, UnresolvedBlock

# ---------------------------------------------------------------------------
# Trigger classification patterns (applied to heading text, case-insensitive)
# ---------------------------------------------------------------------------

_TRIGGER_PATTERNS: list[tuple[re.Pattern[str], TriggerKind]] = [
    (re.compile(r"on\s+session\s+start|on\s+first\s+activation", re.IGNORECASE), "on_session_start"),
    (re.compile(r"on\s+(?:every\s+)?heartbeat", re.IGNORECASE), "on_heartbeat"),
    (
        re.compile(
            r"on\s+(?:every\s+)?message"
            r"|direct\s+messages?"
            r"|responding\s+to\s+(?:dms?|messages?)",
            re.IGNORECASE,
        ),
        "on_message",
    ),
    (re.compile(r"\bworkflow\b|\bsteps\b", re.IGNORECASE), "workflow"),
    (re.compile(r"\bwebhooks?\b", re.IGNORECASE), "webhook"),
    (re.compile(r"\bcron\b|\bschedul", re.IGNORECASE), "cron"),
    (re.compile(r"\btriggers?\b", re.IGNORECASE), "trigger"),
]

_REGION_HEADING_MAX_LEVEL = 2


def _classify_trigger(text: str) -> TriggerKind:
    """Map heading text to a TriggerKind via pattern matching."""
    for pattern, kind in _TRIGGER_PATTERNS:
        if pattern.search(text):
            return kind
    return "unknown"


def segment(bs: BlockStream) -> Stage3Result:
    """Partition *bs* into procedure regions based on L1/L2 headings.

    Every L1 or L2 heading starts a new region; the region extends until
    the next L1/L2 heading (or end of stream).  Blocks that appear before
    the first such heading are emitted as *unresolved* (preamble).

    **Postconditions (checked via assertions):**
    - Every block is in exactly one region **or** in ``unresolved``.
    - Regions do not overlap.
    - Each region contains ≥ 1 block.
    - ``block_ids`` union ∪ unresolved block_ids == all blocks in stream.
    """

    regions: list[ProcedureRegion] = []
    unresolved: list[UnresolvedBlock] = []

    current_region_blocks: list[str] = []
    current_region_start: int | None = None
    current_trigger: TriggerKind = "unknown"
    current_name: str = ""
    current_origin_id: str = ""
    current_origin_span = None
    region_counter = 0

    def _flush_region(end_index: int) -> None:
        nonlocal region_counter
        if not current_region_blocks:
            return
        regions.append(
            ProcedureRegion(
                id=f"r_{region_counter}",
                trigger=current_trigger,
                name_hint=current_name,
                range=BlockRange(
                    start_index=current_region_start,  # type: ignore[arg-type]
                    end_index=end_index,
                ),
                block_ids=list(current_region_blocks),
                origin=Origin(
                    block_id=current_origin_id,
                    span=current_origin_span,
                ),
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
            _flush_region(item.index - 1)
            current_region_blocks = [block.id]
            current_region_start = item.index
            current_trigger = _classify_trigger(block.content or "")
            current_name = block.content or ""
            current_origin_id = block.id
            current_origin_span = block.span
        elif current_region_start is not None:
            current_region_blocks.append(block.id)
        else:
            unresolved.append(
                UnresolvedBlock(
                    block_id=block.id,
                    reason="preamble: before first region heading",
                    raw_content=block.content or "",
                )
            )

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

    unresolved_ids = {u.block_id for u in unresolved}
    assert region_ids & unresolved_ids == set(), "Block in both region and unresolved"
    assert region_ids | unresolved_ids == all_stream_ids, (
        f"Block accounting mismatch: "
        f"{len(region_ids)} in regions + {len(unresolved_ids)} unresolved "
        f"!= {len(all_stream_ids)} total"
    )

    return Stage3Result(regions=regions, unresolved=unresolved)
