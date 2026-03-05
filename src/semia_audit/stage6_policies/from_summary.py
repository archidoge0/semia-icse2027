"""Pass 6.1: PolicyIR from SkillSummary.policies (PRD §3.9)."""

from __future__ import annotations

from ..types import (
    CanonicalContract,
    PolicyIR,
    SkillSummary,
)


def policies_from_summary(
    summary: SkillSummary,
    contract: CanonicalContract,
) -> list[PolicyIR]:
    """Convert SkillSummary.policies (PolicySummary) to PolicyIR with scope binding.

    Each PolicySummary becomes a PolicyIR. scope_functions and scope_intrinsics
    are resolved from applies_to_endpoints via summary.canonical_endpoints and
    contract (which functions call which intrinsics).
    """
    # Build endpoint path -> intrinsic for scope binding
    path_to_intrinsic: dict[str, str] = {}
    for ep in summary.canonical_endpoints:
        path_to_intrinsic[ep.path] = ep.intrinsic

    # Build intrinsic -> list of func_ids that use it
    intrinsic_to_funcs: dict[str, list[str]] = {}
    for func in contract.functions:
        for stmt in func.body:
            if stmt.kind == "SCall":
                intr = stmt.intrinsic  # type: ignore[union-attr]
                intrinsic_to_funcs.setdefault(intr, [])
                if func.id not in intrinsic_to_funcs[intr]:
                    intrinsic_to_funcs[intr].append(func.id)

    policies: list[PolicyIR] = []
    for i, p in enumerate(summary.policies):
        scope_intrinsics: list[str] = []
        scope_functions: list[str] = []
        for path in p.applies_to_endpoints:
            intr = path_to_intrinsic.get(path)
            if intr:
                scope_intrinsics.append(intr)
                for fid in intrinsic_to_funcs.get(intr, []):
                    if fid not in scope_functions:
                        scope_functions.append(fid)
        scope_intrinsics = list(dict.fromkeys(scope_intrinsics))

        policies.append(
            PolicyIR(
                id=f"p_{i}",
                modality=p.modality,
                policy_type=p.policy_type,
                text=p.text,
                scope_functions=scope_functions,
                scope_intrinsics=scope_intrinsics,
                origin_blocks=[],
            )
        )
    return policies
