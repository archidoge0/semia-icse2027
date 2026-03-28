"""DSL004 + DSL005: lowering-readiness checks."""

from __future__ import annotations

import ast

from .allowlists import ALLOWED_INTRINSIC_NAMES
from .types import DslCheckError

_CONTRACT_CLASS = "CanonicalSkillContract"


def _is_data_attribute_access(node: ast.Attribute) -> bool:
    """Allow simple attribute reads like ``message.amount`` or ``target.name``."""
    return isinstance(node.value, ast.Name)


def _walk_body(stmts: list[ast.stmt]) -> list[ast.AST]:
    """Walk only the body statements, not decorators or signatures."""
    nodes: list[ast.AST] = []
    for stmt in stmts:
        for child in ast.walk(stmt):
            nodes.append(child)
    return nodes


def check_dsl004(tree: ast.Module) -> list[DslCheckError]:
    """Prohibit dynamic intrinsic dispatch in action bodies."""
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
                func = node.func
                if isinstance(func, ast.Name) and func.id == "getattr":
                    errors.append(DslCheckError(
                        rule_id="DSL004",
                        message=f"dynamic dispatch via getattr() in action '{method.name}'",
                        symbol=method.name,
                        line=node.lineno,
                    ))
                elif isinstance(func, ast.Attribute):
                    if not _is_data_attribute_access(func):
                        errors.append(DslCheckError(
                            rule_id="DSL004",
                            message=(
                                f"indirect call via attribute '{ast.dump(func)}' "
                                f"in action '{method.name}'"
                            ),
                            symbol=method.name,
                            line=node.lineno,
                        ))
                elif isinstance(func, ast.Subscript):
                    errors.append(DslCheckError(
                        rule_id="DSL004",
                        message=f"call via subscript in action '{method.name}'",
                        symbol=method.name,
                        line=node.lineno,
                    ))
    return errors


def check_dsl005(tree: ast.Module) -> list[DslCheckError]:
    """Verify intrinsic callsites are statically extractable."""
    errors: list[DslCheckError] = []
    for top in tree.body:
        if not (isinstance(top, ast.ClassDef) and top.name == _CONTRACT_CLASS):
            continue
        for method in top.body:
            if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if method.decorator_list:
                errors.append(DslCheckError(
                    rule_id="DSL005",
                    message=f"action '{method.name}' must not have decorators",
                    symbol=method.name,
                    line=method.lineno,
                ))

            for node in _walk_body(method.body):
                if not isinstance(node, ast.Call):
                    continue
                if not isinstance(node.func, ast.Name):
                    continue
                if node.func.id not in ALLOWED_INTRINSIC_NAMES:
                    continue
                if node.starargs if hasattr(node, "starargs") else False:
                    errors.append(DslCheckError(
                        rule_id="DSL005",
                        message=(
                            f"intrinsic '{node.func.id}' called with unsupported "
                            f"splat in action '{method.name}'"
                        ),
                        symbol=method.name,
                        line=node.lineno,
                    ))
    return errors
