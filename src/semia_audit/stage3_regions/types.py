"""Stage-local types for Stage 3 (region inference)."""

from __future__ import annotations

from pydantic import BaseModel

from ..types import BlockId, ProcedureRegion


class UnresolvedBlock(BaseModel):
    """A block that could not be assigned to any procedure region."""

    block_id: BlockId
    reason: str
    raw_content: str


class Stage3Result(BaseModel):
    """Output of Stage 3: regions + unresolved blocks."""

    regions: list[ProcedureRegion]
    unresolved: list[UnresolvedBlock]
