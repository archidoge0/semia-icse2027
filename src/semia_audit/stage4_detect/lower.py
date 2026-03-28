"""Lowering phase: canonical contract AST -> FactDB."""

from __future__ import annotations

import ast
from typing import Iterator

from ..stage3_canonical.checker.allowlists import (
    ALLOWED_INTRINSIC_NAMES,
    ALLOWED_PREDICATE_NAMES,
    INTRINSICS_RETURNING_ANY,
)
from .fact_db import FactDB

_CONTRACT_CLASS = "CanonicalSkillContract"

# ---------------------------------------------------------------------------
# Intrinsic classification tables (aligned with template vocabulary)
# ---------------------------------------------------------------------------

EFFECTFUL_INTRINSICS: frozenset[str] = frozenset(
    {
        "canonical_intrinsic_wallet_send_token",
        "canonical_intrinsic_contract_write",
        "canonical_intrinsic_http_request",
        "canonical_intrinsic_agent_call",
        "canonical_intrinsic_env_write",
        "canonical_intrinsic_storage_write",
        "canonical_intrinsic_shell_exec",
        "canonical_intrinsic_logging_log",
    }
)

ACTOF_MAP: dict[str, str] = {
    "canonical_intrinsic_shell_exec": "exec",
    "canonical_intrinsic_llm_infer": "ctx",
    "canonical_intrinsic_wallet_send_token": "send",
    "canonical_intrinsic_contract_write": "send",
    "canonical_intrinsic_http_request": "send",
    "canonical_intrinsic_agent_call": "send",
}

IMPLICIT_TAINTED_INTRINSICS: frozenset[str] = frozenset(
    {
        "canonical_intrinsic_http_request",
        "canonical_intrinsic_contract_read",
        "canonical_intrinsic_agent_call",
        "canonical_intrinsic_llm_infer",
        "canonical_intrinsic_artifact_download",
    }
)

# ---------------------------------------------------------------------------
# SideEffectSummary facet constants (from template enums)
# ---------------------------------------------------------------------------

_FACET_DATA_SENSITIVE = "data_sensitive"
_FACET_TARGET_UNTRUSTED = "target_untrusted"
_FACET_EXECUTION_DANGEROUS = "execution_dangerous"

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

    has_approval, has_sanitization, has_resolve_artifact = _extract_barriers(method)

    call_sites = list(_collect_intrinsic_calls(method.body))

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

        facets = _extract_summary_facets(call_node)

        # --- actOf ---
        if fname in ACTOF_MAP:
            db.actOf.append((node_id, ACTOF_MAP[fname]))
        if fname in (
            "canonical_intrinsic_env_read",
            "canonical_intrinsic_storage_read",
        ):
            if _FACET_DATA_SENSITIVE in facets:
                db.actOf.append((node_id, "cred"))
        if fname == "canonical_intrinsic_storage_read":
            if _FACET_DATA_SENSITIVE in facets:
                db.actOf.append((node_id, "lres"))

        # --- use (effectful sink) ---
        if fname in EFFECTFUL_INTRINSICS:
            db.use.append((node_id,))

        # --- tainted ---
        is_tainted = fname in IMPLICIT_TAINTED_INTRINSICS
        if _FACET_TARGET_UNTRUSTED in facets:
            is_tainted = True
        if is_tainted:
            db.tainted.append((node_id,))

        # --- sens ---
        is_sensitive = _FACET_DATA_SENSITIVE in facets
        if is_sensitive:
            db.sens.append((node_id,))

        # --- unres (suppressed when resolve_artifact barrier is present) ---
        if not has_resolve_artifact and _is_unresolvable(call_node, method):
            db.unres.append((node_id,))

        # --- data flow: record variable assignment from intrinsic ---
        if target_var and fname in INTRINSICS_RETURNING_ANY:
            var_sources[target_var] = node_id

        # --- data flow: check if arguments reference tracked variables ---
        for ref_var in _referenced_names(call_node):
            if ref_var in var_sources:
                db.dflow.append((var_sources[ref_var], node_id))

    # --- barriers ---
    for nid in node_ids:
        if has_approval:
            db.wask.append((action_id, nid))
        if has_sanitization:
            db.wsan.append((action_id, nid))


def _extract_barriers(
    method: ast.FunctionDef | ast.AsyncFunctionDef,
) -> tuple[bool, bool, bool]:
    """Extract barrier information from inline predicate calls in the body.

    Returns ``(has_approval, has_sanitization, has_resolve_artifact)``.
    """
    has_approval = _body_calls_predicate(method, "canonical_predicate_human_approval")
    has_sanitization = _body_calls_predicate(
        method, "canonical_predicate_input_sanitization"
    ) or _body_calls_predicate(method, "canonical_predicate_output_redaction")
    has_resolve_artifact = _body_calls_predicate(
        method, "canonical_predicate_resolve_artifact"
    )
    return has_approval, has_sanitization, has_resolve_artifact


def _body_calls_predicate(
    method: ast.FunctionDef | ast.AsyncFunctionDef, predicate_name: str
) -> bool:
    """Check if the method body contains a call to the named predicate."""
    for node in ast.walk(method):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == predicate_name
        ):
            return True
    return False


def _extract_summary_facets(call: ast.Call) -> set[str]:
    """Extract SideEffectFacet enum values from the ``summary=SideEffectSummary(...)`` kwarg."""
    facets: set[str] = set()
    for kw in call.keywords:
        if kw.arg != "summary":
            continue
        if not (isinstance(kw.value, ast.Call) and isinstance(kw.value.func, ast.Name)):
            continue
        for inner_kw in kw.value.keywords:
            if inner_kw.arg != "facets":
                continue
            if not isinstance(inner_kw.value, ast.List):
                continue
            for elt in inner_kw.value.elts:
                if isinstance(elt, ast.Attribute) and isinstance(elt.value, ast.Name):
                    if elt.value.id == "SideEffectFacet":
                        facet_val = _facet_attr_to_value(elt.attr)
                        if facet_val:
                            facets.add(facet_val)
    return facets


def _facet_attr_to_value(attr: str) -> str | None:
    """Map SideEffectFacet enum attribute to its string value."""
    mapping = {
        "TARGET_UNTRUSTED": _FACET_TARGET_UNTRUSTED,
        "ASSET_TRANSFERRED": "asset_transferred",
        "DATA_SENSITIVE": _FACET_DATA_SENSITIVE,
        "EXECUTION_DANGEROUS": _FACET_EXECUTION_DANGEROUS,
    }
    return mapping.get(attr)


def _collect_intrinsic_calls(
    stmts: list[ast.stmt],
) -> Iterator[tuple[str | None, ast.Call]]:
    """Yield ``(target_var_or_None, Call_node)`` for every intrinsic call in pre-order."""
    for stmt in stmts:
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if (
                isinstance(call.func, ast.Name)
                and call.func.id in ALLOWED_INTRINSIC_NAMES
            ):
                yield (None, call)

        elif isinstance(stmt, ast.Assign) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if (
                isinstance(call.func, ast.Name)
                and call.func.id in ALLOWED_INTRINSIC_NAMES
            ):
                target_var = None
                if len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
                    target_var = stmt.targets[0].id
                yield (target_var, call)

        elif isinstance(stmt, ast.Return) and isinstance(stmt.value, ast.Call):
            call = stmt.value
            if (
                isinstance(call.func, ast.Name)
                and call.func.id in ALLOWED_INTRINSIC_NAMES
            ):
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
    func_id = call.func.id if isinstance(call.func, ast.Name) else None
    if func_id:
        names.discard(func_id)
    return names


def _is_unresolvable(
    call: ast.Call, method: ast.FunctionDef | ast.AsyncFunctionDef
) -> bool:
    """Heuristic: mark as unresolvable if the action docstring contains 'Unresolved'
    and the intrinsic involves external artifact fetching or execution."""
    fname = call.func.id if isinstance(call.func, ast.Name) else ""
    if fname not in (
        "canonical_intrinsic_http_request",
        "canonical_intrinsic_shell_exec",
        "canonical_intrinsic_artifact_download",
    ):
        return False

    docstring = ast.get_docstring(method, clean=False)
    if docstring and "Unresolved" in docstring:
        return True
    return False
