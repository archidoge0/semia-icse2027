"""DSL005 + DSL006: canonical data model shape and FunctionReturn return discipline."""

from __future__ import annotations

import ast

from .allowlists import INTRINSICS_RETURNING_FUNCTION_RETURN, REQUIRED_DATACLASSES
from .types import DslCheckError

_CANONICAL_DATA_FIELDS = {"payload", "is_sensitive", "is_tainted", "applied_to"}
_FUNCTION_RETURN_FIELDS = {"data"}


def _class_field_names(node: ast.ClassDef) -> set[str]:
    """Extract annotated field names from a dataclass body."""
    names: set[str] = set()
    for item in node.body:
        if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
            names.add(item.target.id)
    return names


def check_dsl005(tree: ast.Module) -> list[DslCheckError]:
    """CanonicalData and FunctionReturn must have the required fields."""
    errors: list[DslCheckError] = []
    found: dict[str, ast.ClassDef] = {}
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name in REQUIRED_DATACLASSES:
            found[node.name] = node

    for name in REQUIRED_DATACLASSES:
        if name not in found:
            errors.append(DslCheckError(
                rule_id="DSL005",
                message=f"required dataclass '{name}' is missing",
                symbol=name,
            ))

    if "CanonicalData" in found:
        fields = _class_field_names(found["CanonicalData"])
        missing = _CANONICAL_DATA_FIELDS - fields
        if missing:
            errors.append(DslCheckError(
                rule_id="DSL005",
                message=f"CanonicalData is missing fields: {sorted(missing)}",
                symbol="CanonicalData",
                line=found["CanonicalData"].lineno,
            ))

    if "FunctionReturn" in found:
        fields = _class_field_names(found["FunctionReturn"])
        missing = _FUNCTION_RETURN_FIELDS - fields
        if missing:
            errors.append(DslCheckError(
                rule_id="DSL005",
                message=f"FunctionReturn is missing fields: {sorted(missing)}",
                symbol="FunctionReturn",
                line=found["FunctionReturn"].lineno,
            ))

    return errors


def _return_annotation_name(node: ast.FunctionDef | ast.AsyncFunctionDef) -> str | None:
    ann = node.returns
    if ann is None:
        return None
    if isinstance(ann, ast.Name):
        return ann.id
    if isinstance(ann, ast.Constant) and isinstance(ann.value, str):
        return ann.value
    return None


def check_dsl006(tree: ast.Module) -> list[DslCheckError]:
    """Intrinsics that return data must annotate -> FunctionReturn."""
    errors: list[DslCheckError] = []
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if node.name not in INTRINSICS_RETURNING_FUNCTION_RETURN:
            continue
        ret = _return_annotation_name(node)
        if ret != "FunctionReturn":
            errors.append(DslCheckError(
                rule_id="DSL006",
                message=f"intrinsic '{node.name}' must return FunctionReturn, got '{ret}'",
                symbol=node.name,
                line=node.lineno,
            ))
    return errors
