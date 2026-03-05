"""Pass 7.2: Gate placement.

Attach each gate to the contract at the appropriate program point:
call-site gates for scoped-intrinsic policies, function entry/exit
gates for scoped-function policies, and global entry gates for
unscoped policies.
"""

from __future__ import annotations

from ..types import (
    CanonicalContract,
    FuncId,
    Gate,
    GatedContract,
    PolicyIR,
    StmtId,
)


def place_gates(
    contract: CanonicalContract,
    policies: list[PolicyIR],
    gates: list[Gate],
) -> GatedContract:
    """Pass 7.2 — attach gates to contract producing a GatedContract."""

    policy_index = {p.id: p for p in policies}
    function_entry_gates: dict[FuncId, list[Gate]] = {}
    function_exit_gates: dict[FuncId, list[Gate]] = {}
    callsite_gates: dict[StmtId, list[Gate]] = {}

    # Build index: intrinsic → list of (func_id, stmt_id)
    intrinsic_callsites: dict[str, list[tuple[FuncId, StmtId]]] = {}
    for func in contract.functions:
        for stmt in func.body:
            if stmt.kind == "SCall":
                intr = stmt.intrinsic  # type: ignore[union-attr]
                intrinsic_callsites.setdefault(intr, [])
                intrinsic_callsites[intr].append((func.id, stmt.id))  # type: ignore[union-attr]

    for gate in gates:
        policy = policy_index.get(gate.policies[0]) if gate.policies else None
        if not policy:
            continue

        placed = False

        # (a) Scope by intrinsics → callsite gates
        if policy.scope_intrinsics:
            for intr in policy.scope_intrinsics:
                for _func_id, stmt_id in intrinsic_callsites.get(intr, []):
                    callsite_gates.setdefault(stmt_id, [])
                    callsite_gates[stmt_id].append(gate)
                    placed = True

        # (b) Scope by functions (no intrinsic scope) → function entry/exit
        if not placed and policy.scope_functions:
            for func_id in policy.scope_functions:
                if gate.when == "POST":
                    function_exit_gates.setdefault(func_id, [])
                    function_exit_gates[func_id].append(gate)
                else:
                    function_entry_gates.setdefault(func_id, [])
                    function_entry_gates[func_id].append(gate)
                placed = True

        # (c) Global (no scope) → all function entries
        if not placed:
            for func in contract.functions:
                function_entry_gates.setdefault(func.id, [])
                function_entry_gates[func.id].append(gate)

    return GatedContract(
        phase="gated",
        globals=contract.globals,
        consts=contract.consts,
        functions=contract.functions,
        policies=policies,
        function_entry_gates=function_entry_gates,
        function_exit_gates=function_exit_gates,
        callsite_gates=callsite_gates,
    )
