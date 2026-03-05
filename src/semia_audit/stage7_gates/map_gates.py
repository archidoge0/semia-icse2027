"""Pass 7.1: Policy → Gate mapping.

Analogous to inserting runtime checks at specific program points
(e.g. AddressSanitizer inserting checks before memory accesses).
Each policy maps to a gate by fixed rules derived from policy_type
and modality.
"""

from __future__ import annotations

from ..types import (
    Gate,
    GateAction,
    GateWhen,
    PCall,
    PTrue,
    PolicyIR,
    Pred,
)
from .types import UnresolvedGate

# ---------------------------------------------------------------------------
# Action derivation: policy_type (+ modality for fallback) → GateAction
# ---------------------------------------------------------------------------

_ACTION_BY_TYPE: dict[str, GateAction] = {
    "approval": "REQUIRE_HUMAN_APPROVAL",
    "sandbox": "BLOCK",
    "fail_closed": "BLOCK",
    "auth_required": "BLOCK",
    "scope_restriction": "BLOCK",
    "rate_limit": "WARN",
    "logging": "LOG",
}

_ACTION_BY_MODALITY: dict[str, GateAction] = {
    "MUST": "BLOCK",
    "MUST_NOT": "BLOCK",
    "SHOULD": "WARN",
    "MAY": "LOG",
}

# ---------------------------------------------------------------------------
# When derivation: policy_type → GateWhen
# ---------------------------------------------------------------------------

_WHEN_PRE: frozenset[str] = frozenset({
    "approval", "auth_required", "secrecy", "sandbox",
    "fail_closed", "scope_restriction", "rate_limit", "other",
})

_WHEN_POST: frozenset[str] = frozenset({"logging"})


def _derive_action(policy: PolicyIR) -> GateAction:
    if policy.policy_type == "secrecy" and policy.modality == "MUST_NOT":
        return "BLOCK"
    if policy.policy_type in _ACTION_BY_TYPE:
        return _ACTION_BY_TYPE[policy.policy_type]
    return _ACTION_BY_MODALITY.get(policy.modality, "WARN")


def _derive_when(policy: PolicyIR) -> GateWhen:
    if policy.policy_type in _WHEN_POST:
        return "POST"
    return "PRE"


def _derive_predicate(policy: PolicyIR) -> Pred:
    if policy.policy_type == "secrecy" and "env.read" in policy.scope_intrinsics:
        return PCall(name="has_secret", args={})
    return PTrue()


def map_gates(
    policies: list[PolicyIR],
) -> tuple[list[Gate], list[UnresolvedGate]]:
    """Pass 7.1 — map each PolicyIR to a Gate via fixed rules.

    Returns (gates, unresolved). Every policy produces exactly one gate;
    no policy is left unresolved in the current rule set.
    """
    gates: list[Gate] = []
    unresolved: list[UnresolvedGate] = []

    for i, policy in enumerate(policies):
        gates.append(
            Gate(
                id=f"g_{i}",
                when=_derive_when(policy),
                predicate=_derive_predicate(policy),
                action=_derive_action(policy),
                reason=policy.text[:120],
                policies=[policy.id],
                origin_blocks=list(policy.origin_blocks),
            )
        )

    return gates, unresolved
