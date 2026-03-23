"""DSL007: action method shape inside CanonicalSkillContract."""

from __future__ import annotations

import ast

from .types import DslCheckError

_CONTRACT_CLASS = "CanonicalSkillContract"

_ALLOWED_STMT_TYPES: tuple[type, ...] = (
    ast.Pass,
    ast.Assign,
    ast.AnnAssign,
    ast.AugAssign,
    ast.Return,
    ast.Expr,
    ast.If,
    ast.For,
    ast.While,
    ast.With,
    ast.Break,
    ast.Continue,
)

_FORBIDDEN_STMT_TYPES: dict[type, str] = {
    ast.Import: "import statement",
    ast.ImportFrom: "import statement",
    ast.ClassDef: "nested class definition",
    ast.FunctionDef: "nested function definition",
    ast.AsyncFunctionDef: "nested async function definition",
    ast.Global: "global statement",
    ast.Nonlocal: "nonlocal statement",
    ast.Delete: "delete statement",
    ast.Assert: "assert statement",
    ast.Try: "try/except block",
}


def _check_body_statements(
    stmts: list[ast.stmt],
    method_name: str,
) -> list[DslCheckError]:
    errors: list[DslCheckError] = []
    for stmt in stmts:
        for forbidden_type, desc in _FORBIDDEN_STMT_TYPES.items():
            if isinstance(stmt, forbidden_type):
                errors.append(DslCheckError(
                    rule_id="DSL007",
                    message=f"unsupported {desc} in action '{method_name}'",
                    symbol=method_name,
                    line=stmt.lineno,
                ))
                break
        if isinstance(stmt, (ast.If, ast.For, ast.While, ast.With)):
            child_stmts: list[ast.stmt] = []
            if hasattr(stmt, "body"):
                child_stmts.extend(stmt.body)
            if hasattr(stmt, "orelse"):
                child_stmts.extend(stmt.orelse)
            errors.extend(_check_body_statements(child_stmts, method_name))
    return errors


def check_dsl007(tree: ast.Module) -> list[DslCheckError]:
    """Validate action method shape inside CanonicalSkillContract."""
    errors: list[DslCheckError] = []
    for top in tree.body:
        if not (isinstance(top, ast.ClassDef) and top.name == _CONTRACT_CLASS):
            continue
        for item in top.body:
            if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not item.args.args or item.args.args[0].arg != "self":
                errors.append(DslCheckError(
                    rule_id="DSL007",
                    message=f"action '{item.name}' must have 'self' as first parameter",
                    symbol=item.name,
                    line=item.lineno,
                ))
            errors.extend(_check_body_statements(item.body, item.name))
    return errors
