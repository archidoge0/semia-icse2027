"""DSL002: allowed call targets in action bodies."""

from __future__ import annotations

import ast

from .allowlists import ALLOWED_CALL_TARGETS
from .types import DslCheckError

_CONTRACT_CLASS = "CanonicalSkillContract"


def _call_target_name(node: ast.Call) -> str | None:
    """Return the function name for a simple ``Name(...)`` call, else None."""
    if isinstance(node.func, ast.Name):
        return node.func.id
    return None


def _walk_body(stmts: list[ast.stmt]) -> list[ast.AST]:
    """Walk only the body statements, not decorators or signatures."""
    nodes: list[ast.AST] = []
    for stmt in stmts:
        nodes.append(stmt)
        for child in ast.walk(stmt):
            if child is not stmt:
                nodes.append(child)
    return nodes


def check_dsl002(tree: ast.Module) -> list[DslCheckError]:
    """All calls in action bodies must target canonical intrinsics, predicates, or known constructors."""
    errors: list[DslCheckError] = []
    for top in tree.body:
        if not (isinstance(top, ast.ClassDef) and top.name == _CONTRACT_CLASS):
            continue
        for method in top.body:
            if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for node in _walk_body(method.body):
                if not isinstance(node, ast.Call):
                    continue
                if isinstance(node.func, ast.Attribute):
                    continue
                name = _call_target_name(node)
                if name is None:
                    errors.append(DslCheckError(
                        rule_id="DSL002",
                        message=f"unsupported call expression in action '{method.name}'",
                        symbol=method.name,
                        line=getattr(node, "lineno", None),
                    ))
                    continue
                if name not in ALLOWED_CALL_TARGETS:
                    errors.append(DslCheckError(
                        rule_id="DSL002",
                        message=f"call to unknown function '{name}' in action '{method.name}'",
                        symbol=name,
                        line=node.lineno,
                    ))
    return errors
