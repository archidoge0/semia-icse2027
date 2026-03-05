"""Stage-local types for Stage 7 (gate reasoning / insertion)."""

from __future__ import annotations

from pydantic import BaseModel

from ..types import GatedContract, PolicyId


class UnresolvedGate(BaseModel):
    """A policy that could not be mapped to a concrete gate."""

    policy_id: PolicyId
    reason: str
    raw_policy_text: str


class Stage7Result(BaseModel):
    """Output of Stage 7: gated contract + unresolved gates."""

    contract: GatedContract
    unresolved: list[UnresolvedGate]
