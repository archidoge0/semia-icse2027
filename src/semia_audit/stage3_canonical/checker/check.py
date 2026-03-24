"""Main entry point: run all DSL checker passes and return aggregated result."""

from __future__ import annotations

import ast

from .actions import check_dsl007
from .data_model import check_dsl005, check_dsl006
from .intrinsics import check_dsl004
from .lowering_ready import check_dsl008, check_dsl009
from .policies import check_dsl003
from .schema import check_dsl001, check_dsl002
from .types import DslCheckError, DslCheckResult


def check(source: str) -> DslCheckResult:
    """Parse *source* and run all DSL rules, returning an aggregated result.

    Short-circuits on parse failure.  Otherwise every pass runs and all
    errors are collected.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return DslCheckResult(
            ok=False,
            errors=[DslCheckError(
                rule_id="PARSE",
                message=f"SyntaxError: {exc}",
                line=exc.lineno,
                column=exc.offset,
            )],
        )

    errors: list[DslCheckError] = []
    errors.extend(check_dsl001(tree))
    errors.extend(check_dsl002(tree))
    errors.extend(check_dsl003(tree))
    errors.extend(check_dsl004(tree))
    errors.extend(check_dsl005(tree))
    errors.extend(check_dsl006(tree))
    errors.extend(check_dsl007(tree))
    errors.extend(check_dsl008(tree))
    errors.extend(check_dsl009(tree))

    return DslCheckResult(ok=len(errors) == 0, errors=errors)
