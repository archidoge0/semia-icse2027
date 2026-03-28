"""DSL001: canonical contract shape."""

from __future__ import annotations

import ast

from .types import DslCheckError

_CONTRACT_CLASS = "CanonicalSkillContract"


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
    return []
