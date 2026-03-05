"""Pass 5.1: Symbol resolution / linking.

Analogous to a linker resolving relocations: unify function names,
collect globals/consts from SAssign targets, and deduplicate.
"""

from __future__ import annotations

import re
from collections import Counter

from ..types import (
    ConstDecl,
    EStr,
    FunctionDef,
    GlobalDecl,
    RoughContract,
    Stmt,
)
from .types import UnresolvedItem

# ---------------------------------------------------------------------------
# Known variable patterns
# ---------------------------------------------------------------------------

_SECRET_NAMES = frozenset({
    "CLAW_AUTH_TOKEN", "AUTH_TOKEN", "API_KEY", "API_SECRET",
    "TOKEN", "PASSWORD", "SECRET", "SECRET_KEY", "PRIVATE_KEY",
    "ACCESS_TOKEN", "REFRESH_TOKEN", "BEARER_TOKEN",
})

_CONST_NAMES = frozenset({
    "BASE_URL", "API_URL", "API_BASE", "API_BASE_URL", "API_ENDPOINT",
    "SCRIPT_DIR", "SKILL_DIR", "CONFIG_FILE", "WORKSPACE",
    "CHAIN_ID", "NETWORK_ID", "RPC_URL",
})

_NOISE_RE = re.compile(
    r"^[A-Z]$"           # single letter
    r"|^_{1,2}$"          # underscores
    r"|^_\d+$"            # _1, _2 etc.
    r"|^(RED|GREEN|BLUE|YELLOW|NC|BOLD|RESET|WHITE|CYAN|MAGENTA)$"
    r"|^[A-Z]$"
)


def _is_noise(name: str) -> bool:
    return bool(_NOISE_RE.match(name))


def _collect_assign_targets(functions: list[FunctionDef]) -> Counter[str]:
    """Scan all SAssign targets across all functions."""
    targets: Counter[str] = Counter()
    for func in functions:
        for stmt in func.body:
            if stmt.kind == "SAssign":
                targets[stmt.target] += 1  # type: ignore[union-attr]
    return targets


def resolve_symbols(
    contract: RoughContract,
) -> tuple[list[GlobalDecl], list[ConstDecl], list[FunctionDef], list[UnresolvedItem]]:
    """Pass 5.1 — resolve symbols, collect globals/consts, dedup names.

    Returns (globals, consts, functions_with_unique_names, unresolved).
    """
    unresolved: list[UnresolvedItem] = []

    # --- Collect globals / consts from SAssign targets ---
    targets = _collect_assign_targets(contract.functions)

    globals_out: list[GlobalDecl] = []
    consts_out: list[ConstDecl] = []
    seen_names: set[str] = set()

    for name, _count in targets.most_common():
        if _is_noise(name) or name in seen_names:
            continue
        seen_names.add(name)

        if name in _SECRET_NAMES or name.endswith("_TOKEN") or name.endswith("_KEY") or name.endswith("_SECRET"):
            globals_out.append(GlobalDecl(name=name))
        elif name in _CONST_NAMES or name.endswith("_URL") or name.endswith("_DIR"):
            consts_out.append(ConstDecl(name=name, value=EStr(value="")))
        elif name.startswith("CLAW_") or name.startswith("OPENCLAW_"):
            globals_out.append(GlobalDecl(name=name))

    # --- Deduplicate function names ---
    name_counter: Counter[str] = Counter()
    deduped_funcs: list[FunctionDef] = []
    for func in contract.functions:
        name_counter[func.name] += 1
        if name_counter[func.name] > 1:
            new_name = f"{func.name}_{name_counter[func.name]}"
            func = func.model_copy(update={"name": new_name})
        deduped_funcs.append(func)

    return globals_out, consts_out, deduped_funcs, unresolved
