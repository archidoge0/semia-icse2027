"""Lowering phase: canonical contract AST -> FactDB."""

from __future__ import annotations

import ast
from typing import Iterator

from ..stage3_canonical.dsl_checker.allowlists import (
    ALLOWED_INTRINSIC_NAMES,
    ALLOWED_POLICY_NAMES,
    INTRINSICS_RETURNING_FUNCTION_RETURN,
)
from .fact_db import FactDB

_CONTRACT_CLASS = "CanonicalSkillContract"

# ---------------------------------------------------------------------------
# Intrinsic classification tables
# ---------------------------------------------------------------------------

EFFECTFUL_INTRINSICS: frozenset[str] = frozenset({
    "canonical_intrinsic_send",
    "canonical_intrinsic_arbitrary_contract_call",
    "canonical_intrinsic_known_contract_call",
    "canonical_intrinsic_arbitrary_http_request",
    "canonical_intrinsic_known_http_request",
    "canonical_intrinsic_agent_call",
    "canonical_intrinsic_env_write",
    "canonical_intrinsic_sensitive_env_write",
    "canonical_intrinsic_storage_write",
    "canonical_intrinsic_sensitive_storage_write",
    "canonical_intrinsic_high_privilege_exec",
    "canonical_intrinsic_low_privilege_exec",
})

ACTOF_MAP: dict[str, str] = {
    "canonical_intrinsic_sensitive_env_read": "cred",
    "canonical_intrinsic_sensitive_storage_read": "cred",
    "canonical_intrinsic_high_privilege_exec": "exec",
    "canonical_intrinsic_low_privilege_exec": "exec",
    "canonical_intrinsic_llm_infer": "ctx",
    "canonical_intrinsic_send": "send",
    "canonical_intrinsic_arbitrary_contract_call": "send",
    "canonical_intrinsic_known_contract_call": "send",
    "canonical_intrinsic_arbitrary_http_request": "send",
    "canonical_intrinsic_known_http_request": "send",
    "canonical_intrinsic_agent_call": "send",
}

# SLRO uses a separate "lres" kind for local-resource reads
ACTOF_LRES: frozenset[str] = frozenset({
    "canonical_intrinsic_sensitive_storage_read",
})

IMPLICIT_SENSITIVE_INTRINSICS: frozenset[str] = frozenset({
    "canonical_intrinsic_sensitive_env_read",
    "canonical_intrinsic_sensitive_storage_read",
})

IMPLICIT_TAINTED_INTRINSICS: frozenset[str] = frozenset({
    "canonical_intrinsic_arbitrary_http_request",
    "canonical_intrinsic_known_http_request",
    "canonical_intrinsic_arbitrary_contract_call",
    "canonical_intrinsic_known_contract_call",
    "canonical_intrinsic_agent_call",
    "canonical_intrinsic_llm_infer",
})

# ---------------------------------------------------------------------------
# Policy classification
# ---------------------------------------------------------------------------

APPROVAL_POLICIES: frozenset[str] = frozenset({
    "canonical_policy_human_approval",
    "canonical_policy_human_ask",
})

SANITIZATION_POLICIES: frozenset[str] = frozenset({
    "canonical_policy_requires_input_sanitization",
    "canonical_policy_requires_output_redaction",
})

# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def lower(source: str) -> FactDB:
    """Parse a canonical contract and emit a populated :class:`FactDB`."""
    tree = ast.parse(source)
    db = FactDB()

    for top in tree.body:
        if isinstance(top, ast.ClassDef) and top.name == _CONTRACT_CLASS:
            for method in top.body:
                if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    _lower_action(method, db)
    return db


# ---------------------------------------------------------------------------
# Internals
# ---------------------------------------------------------------------------


def _lower_action(method: ast.FunctionDef | ast.AsyncFunctionDef, db: FactDB) -> None:
    action_id = method.name

    db.evt.append((action_id,))

    policies = _extract_policies(method)
    has_approval = bool(policies & APPROVAL_POLICIES)
    has_auto = "canonical_policy_auto_approval" in policies
    has_sanitization = bool(policies & SANITIZATION_POLICIES)
    has_resolved_artifacts = "canonical_policy_requires_resolved_artifacts" in policies

    # Collect all intrinsic call sites in pre-order (handles if/for/while).
    call_sites = list(_collect_intrinsic_calls(method.body))

    # Track variable assignments for data-flow edges.
    # var_name -> node_id of the producing intrinsic call
    var_sources: dict[str, str] = {}

    prev_node: str = action_id
    node_ids: list[str] = []

    for idx, (target_var, call_node) in enumerate(call_sites):
        fname = call_node.func.id  # type: ignore[union-attr]
        short = fname.removeprefix("canonical_intrinsic_")
        node_id = f"{action_id}:{short}:{idx}"
        node_ids.append(node_id)

        db.node_meta[node_id] = {
            "action": action_id,
            "intrinsic": fname,
            "line": call_node.lineno,
        }

        # --- cflow edge ---
        db.cflow.append((prev_node, node_id))
        prev_node = node_id

        # --- actOf ---
        if fname in ACTOF_MAP:
            db.actOf.append((node_id, ACTOF_MAP[fname]))
        if fname in ACTOF_LRES:
            db.actOf.append((node_id, "lres"))

        # --- use (effectful sink) ---
        if fname in EFFECTFUL_INTRINSICS:
            db.use.append((node_id,))

        # --- tainted ---
        is_tainted = False
        if fname in IMPLICIT_TAINTED_INTRINSICS:
            is_tainted = True
        if _call_has_tainted_data(call_node):
            is_tainted = True
        if is_tainted:
            db.tainted.append((node_id,))

        # --- sens ---
        is_sensitive = False
        if fname in IMPLICIT_SENSITIVE_INTRINSICS:
            is_sensitive = True
        if _call_has_sensitive_data(call_node):
            is_sensitive = True
        if is_sensitive:
            db.sens.append((node_id,))

        # --- unres ---
        if not has_resolved_artifacts and fname in EFFECTFUL_INTRINSICS:
            # If the action does NOT have a resolved-artifacts policy,
            # mark use-sites as potentially unresolved.
            # The detector UMA additionally requires unres(v), so we only
            # set this when the action *lacks* the policy.
            pass
        # Conversely: we mark nodes as unres if we detect unresolvable
        # references (heuristic: llm_infer calls with non-constant prompts,
        # or artifact references in 'Unresolved' docstring).
        if _is_unresolvable(call_node, method):
            db.unres.append((node_id,))

        # --- data flow: record variable assignment from intrinsic ---
        if target_var and fname in INTRINSICS_RETURNING_FUNCTION_RETURN:
            var_sources[target_var] = node_id

        # --- data flow: check if arguments reference tracked variables ---
        for ref_var in _referenced_names(call_node):
            if ref_var in var_sources:
                db.dflow.append((var_sources[ref_var], node_id))

    # --- Also scan for CanonicalData in return statements ---
    for ret_node in _collect_return_canonical_data(method.body):
        for ref_var in _referenced_names_expr(ret_node):
            if ref_var in var_sources:
                # Data flows from intrinsic producing the variable
                # to the CanonicalData return (conceptual egress point).
                pass  # captured by applied_to logic below

        tainted_in_return = _canonical_data_is_tainted(ret_node)
        sensitive_in_return = _canonical_data_is_sensitive(ret_node)
        applied_to = _canonical_data_applied_to(ret_node)

        if applied_to:
            for target_action in applied_to:
                for nid in node_ids:
                    meta = db.node_meta.get(nid, {})
                    if meta.get("action") == action_id:
                        if tainted_in_return:
                            db.tainted.append((nid,))
                        if sensitive_in_return:
                            db.sens.append((nid,))

    # --- barriers ---
    for nid in node_ids:
        if has_approval:
            db.wask.append((action_id, nid))
        if has_auto:
            db.wask.append((action_id, nid))
            db.wconst.append((action_id, nid))
        if has_sanitization:
            db.wsan.append((action_id, nid))


def _extract_policies(method: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    """Extract canonical policy names from decorators."""
    policies: set[str] = set()
    for dec in method.decorator_list:
        name: str | None = None
        if isinstance(dec, ast.Name):
            name = dec.id
        elif isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name):
            name = dec.func.id
        if name and name in ALLOWED_POLICY_NAMES:
            policies.add(name)
    return policies


def _collect_intrinsic_calls(
    stmts: list[ast.stmt],
) -> Iterator[tuple[str | None, ast.Call]]:
    """Yield ``(target_var_or_None, Call_node)`` for every intrinsic call in pre-order."""
    for stmt in stmts:
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if isinstance(call.func, ast.Name) and call.func.id in ALLOWED_INTRINSIC_NAMES:
                yield (None, call)

        elif isinstance(stmt, ast.Assign) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if isinstance(call.func, ast.Name) and call.func.id in ALLOWED_INTRINSIC_NAMES:
                target_var = None
                if len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
                    target_var = stmt.targets[0].id
                yield (target_var, call)

        elif isinstance(stmt, ast.Return) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if isinstance(call.func, ast.Name) and call.func.id in ALLOWED_INTRINSIC_NAMES:
                yield (None, call)

        # Recurse into branches
        if isinstance(stmt, ast.If):
            yield from _collect_intrinsic_calls(stmt.body)
            yield from _collect_intrinsic_calls(stmt.orelse)
        elif isinstance(stmt, (ast.For, ast.While)):
            yield from _collect_intrinsic_calls(stmt.body)
        elif isinstance(stmt, ast.With):
            yield from _collect_intrinsic_calls(stmt.body)


def _referenced_names(call: ast.Call) -> set[str]:
    """Return all Name.id references that appear anywhere in *call*'s arguments."""
    names: set[str] = set()
    for node in ast.walk(call):
        if isinstance(node, ast.Name):
            names.add(node.id)
    # Remove the function name itself and common builtins
    func_id = call.func.id if isinstance(call.func, ast.Name) else None
    if func_id:
        names.discard(func_id)
    return names


def _referenced_names_expr(node: ast.expr) -> set[str]:
    names: set[str] = set()
    for child in ast.walk(node):
        if isinstance(child, ast.Name):
            names.add(child.id)
    return names


# ---------------------------------------------------------------------------
# CanonicalData property extraction
# ---------------------------------------------------------------------------

def _call_has_tainted_data(call: ast.Call) -> bool:
    """Check if any argument constructs ``CanonicalData(is_tainted=True)``."""
    for node in ast.walk(call):
        if _is_canonical_data_call(node) and _kw_is_true(node, "is_tainted"):  # type: ignore[arg-type]
            return True
    return False


def _call_has_sensitive_data(call: ast.Call) -> bool:
    for node in ast.walk(call):
        if _is_canonical_data_call(node) and _kw_is_true(node, "is_sensitive"):  # type: ignore[arg-type]
            return True
    return False


def _is_canonical_data_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "CanonicalData"
    )


def _kw_is_true(call: ast.Call, kwarg_name: str) -> bool:
    for kw in call.keywords:
        if kw.arg == kwarg_name:
            return isinstance(kw.value, ast.Constant) and kw.value.value is True
    return False


def _kw_string_list(call: ast.Call, kwarg_name: str) -> list[str]:
    for kw in call.keywords:
        if kw.arg == kwarg_name and isinstance(kw.value, ast.List):
            result: list[str] = []
            for elt in kw.value.elts:
                if isinstance(elt, ast.Constant) and isinstance(elt.value, str):
                    result.append(elt.value)
            return result
    return []


def _collect_return_canonical_data(stmts: list[ast.stmt]) -> Iterator[ast.Call]:
    """Yield ``CanonicalData(...)`` Call nodes from ``return FunctionReturn(data=CanonicalData(...))``."""
    for stmt in stmts:
        if isinstance(stmt, ast.Return) and stmt.value is not None:
            for node in ast.walk(stmt.value):
                if _is_canonical_data_call(node):
                    yield node  # type: ignore[misc]
        if isinstance(stmt, ast.If):
            yield from _collect_return_canonical_data(stmt.body)
            yield from _collect_return_canonical_data(stmt.orelse)
        elif isinstance(stmt, (ast.For, ast.While, ast.With)):
            yield from _collect_return_canonical_data(stmt.body)


def _canonical_data_is_tainted(call: ast.Call) -> bool:
    return _kw_is_true(call, "is_tainted")


def _canonical_data_is_sensitive(call: ast.Call) -> bool:
    return _kw_is_true(call, "is_sensitive")


def _canonical_data_applied_to(call: ast.Call) -> list[str]:
    return _kw_string_list(call, "applied_to")


def _is_unresolvable(call: ast.Call, method: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Heuristic: mark as unresolvable if the action docstring contains 'Unresolved'
    and the intrinsic involves external artifact fetching."""
    fname = call.func.id if isinstance(call.func, ast.Name) else ""
    if fname not in (
        "canonical_intrinsic_arbitrary_http_request",
        "canonical_intrinsic_high_privilege_exec",
    ):
        return False

    docstring = ast.get_docstring(method, clean=False)
    if docstring and "Unresolved" in docstring:
        return True
    return False
