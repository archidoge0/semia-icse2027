"""DSL008 + DSL009: lowering-readiness checks."""

from __future__ import annotations

import ast

from .allowlists import ALLOWED_INTRINSIC_NAMES, ALLOWED_POLICY_NAMES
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


def check_dsl008(tree: ast.Module) -> list[DslCheckError]:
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
                        rule_id="DSL008",
                        message=f"dynamic dispatch via getattr() in action '{method.name}'",
                        symbol=method.name,
                        line=node.lineno,
                    ))
                elif isinstance(func, ast.Attribute):
                    if not _is_data_attribute_access(func):
                        errors.append(DslCheckError(
                            rule_id="DSL008",
                            message=(
                                f"indirect call via attribute '{ast.dump(func)}' "
                                f"in action '{method.name}'"
                            ),
                            symbol=method.name,
                            line=node.lineno,
                        ))
                elif isinstance(func, ast.Subscript):
                    errors.append(DslCheckError(
                        rule_id="DSL008",
                        message=f"call via subscript in action '{method.name}'",
                        symbol=method.name,
                        line=node.lineno,
                    ))
    return errors


def _is_literal_or_name(node: ast.expr) -> bool:
    """Check if an expression is a literal, name, or simple attribute access."""
    if isinstance(node, ast.Constant):
        return True
    if isinstance(node, ast.Name):
        return True
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        return True
    if isinstance(node, (ast.List, ast.Tuple, ast.Set, ast.Dict)):
        return True
    if isinstance(node, ast.Call):
        return True
    if isinstance(node, ast.JoinedStr):
        return True
    if isinstance(node, ast.BinOp):
        return True
    if isinstance(node, ast.UnaryOp):
        return True
    if isinstance(node, ast.IfExp):
        return True
    return False


def check_dsl009(tree: ast.Module) -> list[DslCheckError]:
    """Verify policy decorators and intrinsic callsites are statically extractable."""
    errors: list[DslCheckError] = []
    for top in tree.body:
        if not (isinstance(top, ast.ClassDef) and top.name == _CONTRACT_CLASS):
            continue
        for method in top.body:
            if not isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for dec in method.decorator_list:
                if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name):
                    for kw in dec.keywords:
                        if kw.arg == "condition":
                            if not isinstance(kw.value, ast.Lambda):
                                errors.append(DslCheckError(
                                    rule_id="DSL009",
                                    message=(
                                        f"policy '{dec.func.id}' kwarg 'condition' "
                                        f"must be a lambda on action '{method.name}'"
                                    ),
                                    symbol=method.name,
                                    line=kw.value.lineno if hasattr(kw.value, "lineno") else dec.lineno,
                                ))
                        elif kw.arg in ("question", "reason"):
                            if not isinstance(kw.value, ast.Constant):
                                errors.append(DslCheckError(
                                    rule_id="DSL009",
                                    message=(
                                        f"policy '{dec.func.id}' kwarg '{kw.arg}' "
                                        f"must be a string literal on action '{method.name}'"
                                    ),
                                    symbol=method.name,
                                    line=kw.value.lineno if hasattr(kw.value, "lineno") else dec.lineno,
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
                        rule_id="DSL009",
                        message=(
                            f"intrinsic '{node.func.id}' called with unsupported "
                            f"splat in action '{method.name}'"
                        ),
                        symbol=method.name,
                        line=node.lineno,
                    ))
    return errors
