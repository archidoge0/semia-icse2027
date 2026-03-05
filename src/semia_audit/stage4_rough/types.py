"""Stage-local types for Stage 4 (rough contract / IR lowering)."""

from __future__ import annotations

from pydantic import BaseModel

from ..types import BlockId, RegionId, RoughContract, Stmt


class RegionStmtIR(BaseModel):
    """Extracted statements for one procedure region."""

    region_id: RegionId
    stmts: list[Stmt]
    supporting_blocks: list[BlockId]


class UnresolvedBlock(BaseModel):
    """A block within a region that could not be lowered to any Stmt."""

    block_id: BlockId
    region_id: RegionId
    reason: str
    raw_content: str


class Stage4Result(BaseModel):
    """Output of Stage 4: rough contract + unresolved blocks."""

    contract: RoughContract
    unresolved: list[UnresolvedBlock]
