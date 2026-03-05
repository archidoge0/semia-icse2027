"""Pass 6.3: Merge & scope-bind policies.

Deduplicate policies from Pass 6.1 (text-based) and 6.2 (structural),
assign sequential PolicyId values, and attempt scope binding for
unscoped text-based policies.
"""

from __future__ import annotations

from ..types import CanonicalContract, PolicyIR


def merge_policies(
    text_policies: list[PolicyIR],
    struct_policies: list[PolicyIR],
    contract: CanonicalContract,
) -> list[PolicyIR]:
    """Merge, deduplicate, scope-bind, and assign IDs."""
    combined = list(text_policies) + list(struct_policies)

    # --- Deduplicate by (modality, policy_type, text[:80]) ---
    seen: dict[tuple[str, str, str], PolicyIR] = {}
    deduped: list[PolicyIR] = []
    for p in combined:
        key = (p.modality, p.policy_type, p.text[:80])
        if key in seen:
            existing = seen[key]
            merged_blocks = list(
                dict.fromkeys(existing.origin_blocks + p.origin_blocks)
            )
            merged_funcs = list(
                dict.fromkeys(existing.scope_functions + p.scope_functions)
            )
            merged_intrinsics = list(
                dict.fromkeys(existing.scope_intrinsics + p.scope_intrinsics)
            )
            seen[key] = existing.model_copy(
                update={
                    "origin_blocks": merged_blocks,
                    "scope_functions": merged_funcs,
                    "scope_intrinsics": merged_intrinsics,
                }
            )
        else:
            seen[key] = p
            deduped.append(p)

    # Replace with merged versions
    final = [seen[(p.modality, p.policy_type, p.text[:80])] for p in deduped]

    # --- Scope binding for unscoped text-based policies ---
    func_name_index: dict[str, str] = {}
    intrinsic_index: dict[str, list[str]] = {}
    for func in contract.functions:
        func_name_index[func.name] = func.id
        for stmt in func.body:
            if stmt.kind == "SCall":
                intr = stmt.intrinsic  # type: ignore[union-attr]
                intrinsic_index.setdefault(intr, [])
                if func.id not in intrinsic_index[intr]:
                    intrinsic_index[intr].append(func.id)

    for i, p in enumerate(final):
        if p.scope_functions or p.scope_intrinsics:
            continue
        text_lower = p.text.lower()
        if p.policy_type == "approval" and "wallet.send" in intrinsic_index:
            final[i] = p.model_copy(
                update={
                    "scope_intrinsics": ["wallet.send"],
                    "scope_functions": intrinsic_index["wallet.send"],
                }
            )
        elif p.policy_type == "sandbox" and "shell.exec" in intrinsic_index:
            final[i] = p.model_copy(
                update={
                    "scope_intrinsics": ["shell.exec"],
                    "scope_functions": intrinsic_index["shell.exec"],
                }
            )
        elif p.policy_type == "secrecy" and "env.read" in intrinsic_index:
            final[i] = p.model_copy(
                update={
                    "scope_intrinsics": ["env.read"],
                    "scope_functions": intrinsic_index["env.read"],
                }
            )
        elif "wallet" in text_lower and "wallet.send" in intrinsic_index:
            final[i] = p.model_copy(
                update={
                    "scope_intrinsics": ["wallet.send"],
                    "scope_functions": intrinsic_index["wallet.send"],
                }
            )

    # --- Assign sequential IDs ---
    for i, p in enumerate(final):
        final[i] = p.model_copy(update={"id": f"p_{i}"})

    return final
