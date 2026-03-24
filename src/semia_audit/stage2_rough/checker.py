"""Stage 2 structural checker.

Validates a synthesized rough contract candidate against the rules in
docs/semia_audit/stage2/checker.md.  Returns ``None`` on success or a
list of error strings on failure.
"""

from __future__ import annotations

import ast
import re
from typing import Any

_BUILTIN_TYPES = frozenset({
    "str", "int", "float", "bool", "None", "Any",
    "list", "dict", "tuple", "set", "bytes",
})

_ALWAYS_ALLOWED_IMPORTS = frozenset({"dataclasses", "typing"})


def check(source: str, *, permitted_imports: frozenset[str] = frozenset()) -> list[str]:
    """Run all structural checks.  Returns a list of error strings (empty = pass)."""
    errors: list[str] = []

    try:
        tree = compile(source, "<stage2>", "exec", ast.PyCF_ONLY_AST)
    except SyntaxError as exc:
        errors.append(f"Compilation: SyntaxError: {exc}")
        return errors

    assert isinstance(tree, ast.Module)

    _check_contract_shape(tree, errors)
    _check_imports(tree, permitted_imports, errors)

    contract_cls = _find_contract_class(tree)
    if contract_cls is None:
        return errors

    dataclass_names = _collect_dataclass_names(tree)

    _check_action_bodies(contract_cls, errors)
    _check_related_text_actions(contract_cls, errors)
    _check_related_text_globals(contract_cls, errors)
    _check_related_text_messages(tree, errors)
    _check_related_text_policies(tree, errors)
    _check_message_types(contract_cls, dataclass_names, errors)

    return errors


def _find_contract_class(tree: ast.Module) -> ast.ClassDef | None:
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "RoughSkillContract":
            return node
    return None


def _check_contract_shape(tree: ast.Module, errors: list[str]) -> None:
    count = sum(
        1 for node in tree.body
        if isinstance(node, ast.ClassDef) and node.name == "RoughSkillContract"
    )
    if count != 1:
        errors.append(
            f"Contract shape: expected exactly one RoughSkillContract class, found {count}"
        )


def _check_imports(
    tree: ast.Module,
    permitted_imports: frozenset[str],
    errors: list[str],
) -> None:
    allowed = _ALWAYS_ALLOWED_IMPORTS | permitted_imports
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in allowed:
                    errors.append(f"Imports: unsupported import '{alias.name}'")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                top = node.module.split(".")[0]
                if top not in allowed:
                    errors.append(f"Imports: unsupported import '{node.module}'")


def _check_action_bodies(cls: ast.ClassDef, errors: list[str]) -> None:
    for node in cls.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        body = node.body
        stmts = list(body)

        has_docstring = (
            len(stmts) >= 1
            and isinstance(stmts[0], ast.Expr)
            and isinstance(stmts[0].value, ast.Constant)
            and isinstance(stmts[0].value.value, str)
        )
        remaining = stmts[1:] if has_docstring else stmts

        if len(remaining) != 1 or not isinstance(remaining[0], ast.Pass):
            errors.append(
                f"Action bodies: action '{node.name}' body must be docstring + pass"
            )


def _get_docstring(node: Any) -> str | None:
    body = getattr(node, "body", None)
    if not body or not isinstance(body, list):
        return None
    first = body[0]
    if isinstance(first, ast.Expr):
        val = first.value
        if isinstance(val, ast.Constant) and isinstance(val.value, str):
            return val.value
    return None


def _check_related_text_actions(cls: ast.ClassDef, errors: list[str]) -> None:
    for node in cls.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        doc = _get_docstring(node)
        if not doc or "Related text:" not in doc:
            errors.append(
                f"Related text: '{node.name}' missing Related text in docstring"
            )


def _check_related_text_globals(cls: ast.ClassDef, errors: list[str]) -> None:
    prev_ann: ast.AnnAssign | None = None
    for node in cls.body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            prev_ann = node
            continue
        if prev_ann is not None and isinstance(node, ast.Expr):
            val = node.value
            if isinstance(val, ast.Constant) and isinstance(val.value, str):
                if "Related text:" not in val.value:
                    name = prev_ann.target.id  # type: ignore[union-attr]
                    errors.append(
                        f"Related text: '{name}' missing Related text in docstring"
                    )
                prev_ann = None
                continue
        if prev_ann is not None:
            name = prev_ann.target.id  # type: ignore[union-attr]
            errors.append(
                f"Related text: '{name}' missing Related text in docstring"
            )
            prev_ann = None
    if prev_ann is not None:
        name = prev_ann.target.id  # type: ignore[union-attr]
        errors.append(
            f"Related text: '{name}' missing Related text in docstring"
        )


def _check_related_text_messages(tree: ast.Module, errors: list[str]) -> None:
    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        if node.name == "RoughSkillContract":
            continue
        if not _is_dataclass(node):
            continue
        doc = _get_docstring(node)
        if not doc or "Related text:" not in doc:
            errors.append(
                f"Related text: '{node.name}' missing Related text in docstring"
            )


def _check_related_text_policies(tree: ast.Module, errors: list[str]) -> None:
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        doc = _get_docstring(node)
        if not doc or "Related text:" not in doc:
            errors.append(
                f"Related text: '{node.name}' missing Related text in docstring"
            )


def _is_dataclass(cls: ast.ClassDef) -> bool:
    for deco in cls.decorator_list:
        if isinstance(deco, ast.Name) and deco.id == "dataclass":
            return True
        if isinstance(deco, ast.Attribute) and deco.attr == "dataclass":
            return True
    return False


def _collect_dataclass_names(tree: ast.Module) -> frozenset[str]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and _is_dataclass(node):
            names.add(node.name)
    return frozenset(names)


def _check_message_types(
    cls: ast.ClassDef,
    dataclass_names: frozenset[str],
    errors: list[str],
) -> None:
    for node in cls.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for arg in node.args.args:
            if arg.arg == "self":
                continue
            ann = arg.annotation
            if ann is None:
                continue
            type_name = _annotation_name(ann)
            if type_name is None:
                continue
            if type_name in _BUILTIN_TYPES:
                continue
            if type_name in dataclass_names:
                continue
            errors.append(
                f"Message types: action '{node.name}' references "
                f"undefined message '{type_name}'"
            )


def _annotation_name(ann: ast.expr) -> str | None:
    if isinstance(ann, ast.Name):
        return ann.id
    if isinstance(ann, ast.Attribute):
        return ann.attr
    if isinstance(ann, ast.Constant):
        return str(ann.value)
    return None


