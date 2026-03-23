"""DSL003: allowed policy decorators on action methods."""

from __future__ import annotations

import ast

from .allowlists import ALLOWED_POLICY_NAMES
from .types import DslCheckError

_CONTRACT_CLASS = "CanonicalSkillContract"


def _decorator_name(node: ast.expr) -> str | None:
    """Extract the policy function name from a decorator AST node."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return node.func.id
    return None


def check_dsl003(tree: ast.Module) -> list[DslCheckError]:
    """Action decorators must belong to the canonical policy allowlist."""
    errors: list[DslCheckError] = []
    for node in tree.body:
        if not (isinstance(node, ast.ClassDef) and node.name == _CONTRACT_CLASS):
            continue
        for item in node.body:
            if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in item.decorator_list:
                name = _decorator_name(dec)
                if name is None:
                    errors.append(DslCheckError(
                        rule_id="DSL003",
                        message=f"dynamically constructed decorator on action '{item.name}'",
                        symbol=item.name,
                        line=dec.lineno,
                        column=dec.col_offset,
                    ))
                    continue
                if name not in ALLOWED_POLICY_NAMES:
                    errors.append(DslCheckError(
                        rule_id="DSL003",
                        message=f"unknown policy decorator '{name}' on action '{item.name}'",
                        symbol=item.name,
                        line=dec.lineno,
                    ))
    return errors
