"""Stage-local types for Stage 5 (canonical contract)."""

from __future__ import annotations

from pydantic import BaseModel

from ..types import CanonicalContract, FuncId, StmtId


class UnresolvedItem(BaseModel):
    """An item that could not be normalized in Stage 5."""

    stmt_id: StmtId | None = None
    func_id: FuncId
    kind: str  # "symbol" | "intrinsic" | "control"
    reason: str
    raw_content: str


class Stage5Result(BaseModel):
    """Output of Stage 5: canonical contract + unresolved items."""

    contract: CanonicalContract
    unresolved: list[UnresolvedItem]
