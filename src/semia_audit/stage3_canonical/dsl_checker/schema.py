"""DSL001 + DSL002: canonical contract shape and allowed top-level definitions."""

from __future__ import annotations

import ast

from .allowlists import (
    ALLOWED_INTRINSIC_NAMES,
    ALLOWED_POLICY_NAMES,
)
from .types import DslCheckError

_ALLOWED_TOP_LEVEL_FUNC_NAMES = ALLOWED_INTRINSIC_NAMES | ALLOWED_POLICY_NAMES
_CONTRACT_CLASS = "CanonicalSkillContract"


def _has_dataclass_decorator(node: ast.ClassDef) -> bool:
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "dataclass":
            return True
        if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name) and dec.func.id == "dataclass":
            return True
    return False


def check_dsl001(tree: ast.Module) -> list[DslCheckError]:
    """Exactly one CanonicalSkillContract class."""
    contracts = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef) and node.name == _CONTRACT_CLASS
    ]
    if len(contracts) == 0:
        return [DslCheckError(
            rule_id="DSL001",
            message=f"expected exactly one {_CONTRACT_CLASS} class, found none",
        )]
    if len(contracts) > 1:
        return [DslCheckError(
            rule_id="DSL001",
            message=f"expected exactly one {_CONTRACT_CLASS} class, found {len(contracts)}",
            line=contracts[1].lineno,
        )]
    node = contracts[0]
    if not isinstance(node, ast.ClassDef):
        return [DslCheckError(
            rule_id="DSL001",
            message=f"{_CONTRACT_CLASS} must be a class definition",
            line=node.lineno,
        )]
    return []


def check_dsl002(tree: ast.Module) -> list[DslCheckError]:
    """All top-level definitions must belong to the canonical surface."""
    errors: list[DslCheckError] = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        if isinstance(node, ast.ClassDef):
            if node.name == _CONTRACT_CLASS or _has_dataclass_decorator(node):
                continue
            errors.append(DslCheckError(
                rule_id="DSL002",
                message=f"unsupported top-level class '{node.name}' (must be @dataclass or {_CONTRACT_CLASS})",
                symbol=node.name,
                line=node.lineno,
            ))
            continue
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name in _ALLOWED_TOP_LEVEL_FUNC_NAMES:
                continue
            errors.append(DslCheckError(
                rule_id="DSL002",
                message=f"unsupported top-level function '{node.name}'",
                symbol=node.name,
                line=node.lineno,
            ))
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            continue
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            errors.append(DslCheckError(
                rule_id="DSL002",
                message="unsupported top-level assignment",
                line=node.lineno,
            ))
            continue
        errors.append(DslCheckError(
            rule_id="DSL002",
            message=f"unsupported top-level statement ({type(node).__name__})",
            line=node.lineno,
        ))
    return errors
