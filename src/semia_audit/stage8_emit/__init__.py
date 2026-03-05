"""Stage 8: Emit Canonical+Gated Contract.

Fully deterministic.  Serializes the GatedContract from Stage 7 to a
self-contained JSON artifact.  Validates round-trip deserialization and
internal reference consistency (no dangling FuncId, StmtId, PolicyId,
or GateId references).
"""

from __future__ import annotations

import json
from pathlib import Path

from ..types import GatedContract, Stmt


def _collect_stmt_ids(body: list[Stmt]) -> set[str]:
    """Recursively collect all StmtIds from a statement list."""
    ids: set[str] = set()
    for stmt in body:
        ids.add(stmt.id)  # type: ignore[union-attr]
        if stmt.kind == "SIf":
            ids |= _collect_stmt_ids(stmt.then_body)  # type: ignore[union-attr]
            ids |= _collect_stmt_ids(stmt.else_body)  # type: ignore[union-attr]
        elif stmt.kind == "SWhile":
            ids |= _collect_stmt_ids(stmt.body)  # type: ignore[union-attr]
        elif stmt.kind == "SForEach":
            ids |= _collect_stmt_ids(stmt.body)  # type: ignore[union-attr]
        elif stmt.kind == "STry":
            ids |= _collect_stmt_ids(stmt.body)  # type: ignore[union-attr]
            ids |= _collect_stmt_ids(stmt.except_body)  # type: ignore[union-attr]
    return ids


def _collect_scall_stmt_ids(body: list[Stmt]) -> set[str]:
    """Recursively collect StmtIds of SCall statements only."""
    ids: set[str] = set()
    for stmt in body:
        if stmt.kind == "SCall":
            ids.add(stmt.id)  # type: ignore[union-attr]
        elif stmt.kind == "SIf":
            ids |= _collect_scall_stmt_ids(stmt.then_body)  # type: ignore[union-attr]
            ids |= _collect_scall_stmt_ids(stmt.else_body)  # type: ignore[union-attr]
        elif stmt.kind == "SWhile":
            ids |= _collect_scall_stmt_ids(stmt.body)  # type: ignore[union-attr]
        elif stmt.kind == "SForEach":
            ids |= _collect_scall_stmt_ids(stmt.body)  # type: ignore[union-attr]
        elif stmt.kind == "STry":
            ids |= _collect_scall_stmt_ids(stmt.body)  # type: ignore[union-attr]
            ids |= _collect_scall_stmt_ids(stmt.except_body)  # type: ignore[union-attr]
    return ids


def _validate_references(contract: GatedContract) -> list[str]:
    """Check for dangling references across the contract.

    Returns a list of error messages (empty = valid).
    """
    errors: list[str] = []

    func_ids = {f.id for f in contract.functions}
    policy_ids = {p.id for p in contract.policies}

    all_stmt_ids: set[str] = set()
    scall_stmt_ids: set[str] = set()
    for func in contract.functions:
        all_stmt_ids |= _collect_stmt_ids(func.body)
        scall_stmt_ids |= _collect_scall_stmt_ids(func.body)

    for key in contract.function_entry_gates:
        if key not in func_ids:
            errors.append(f"function_entry_gates key '{key}' is not a valid FuncId")

    for key in contract.function_exit_gates:
        if key not in func_ids:
            errors.append(f"function_exit_gates key '{key}' is not a valid FuncId")

    for key in contract.callsite_gates:
        if key not in scall_stmt_ids:
            errors.append(
                f"callsite_gates key '{key}' is not a valid StmtId of an SCall"
            )

    gate_ids: set[str] = set()
    for gates in (
        *contract.function_entry_gates.values(),
        *contract.function_exit_gates.values(),
        *contract.callsite_gates.values(),
    ):
        for gate in gates:
            if gate.id in gate_ids:
                pass  # gates may appear at multiple sites
            gate_ids.add(gate.id)
            for pid in gate.policies:
                if pid not in policy_ids:
                    errors.append(
                        f"Gate '{gate.id}' references PolicyId '{pid}' "
                        f"which does not exist"
                    )

    for policy in contract.policies:
        for fid in policy.scope_functions:
            if fid not in func_ids:
                errors.append(
                    f"Policy '{policy.id}' scope_functions references "
                    f"FuncId '{fid}' which does not exist"
                )

    return errors


def run_stage8(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Serialize GatedContract to final JSON artifact with round-trip check."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"

    stage7_path = Path("output/stage7") / f"{stem}.json"
    if not stage7_path.exists():
        raise FileNotFoundError(
            f"Stage 7 output not found: {stage7_path}  (run stage 7 first)"
        )

    s7_raw = json.loads(stage7_path.read_text(encoding="utf-8"))
    contract = GatedContract.model_validate(s7_raw["contract"])

    contract_json = contract.model_dump()

    # Round-trip validation
    rt = GatedContract.model_validate(contract_json)
    assert rt.phase == contract.phase
    assert len(rt.functions) == len(contract.functions)
    assert len(rt.policies) == len(contract.policies)
    assert len(rt.function_entry_gates) == len(contract.function_entry_gates)
    assert len(rt.function_exit_gates) == len(contract.function_exit_gates)
    assert len(rt.callsite_gates) == len(contract.callsite_gates)

    # Dangling-reference validation
    ref_errors = _validate_references(contract)
    if ref_errors:
        msg = "; ".join(ref_errors[:10])
        raise ValueError(
            f"Contract has dangling references ({len(ref_errors)} issues): {msg}"
        )

    out_path = output_dir / f"{stem}.json"
    out_path.write_text(
        json.dumps(contract_json, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
