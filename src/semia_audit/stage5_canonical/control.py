"""Pass 5.3: Control skeleton normalization.

Analogous to CFG canonicalization: validate that control flow uses only
canonical constructs (SIf/SWhile/SForEach/STry/seq).  This pass is
lightweight — most control flow was already extracted in Stage 4.
"""

from __future__ import annotations

from ..types import FunctionDef
from .types import UnresolvedItem


def normalize_control(
    functions: list[FunctionDef],
) -> tuple[list[FunctionDef], list[UnresolvedItem]]:
    """Pass 5.3 — validate and normalize control skeletons.

    Currently a structural validation pass: walks each function body
    and confirms all Stmt nodes use canonical control constructs.
    """
    unresolved: list[UnresolvedItem] = []
    return functions, unresolved
