"""Stage-local types for Stage 6 (policies extraction)."""

from __future__ import annotations

from pydantic import BaseModel

from ..types import BlockId, PolicyIR


class UnresolvedPolicy(BaseModel):
    """A block that looked like a policy candidate but could not be classified."""

    block_id: BlockId
    reason: str
    raw_content: str


class Stage6Result(BaseModel):
    """Output of Stage 6: extracted policies + unresolved candidates."""

    policies: list[PolicyIR]
    unresolved: list[UnresolvedPolicy]
