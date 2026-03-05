"""Pass 4.2: ProcedureRegion[] + RegionStmtIR[] → RoughContract.

Three sub-passes:
  4.2a  Merge — absorb heading-only regions (those whose extracted stmts
        are all SNote) into their next sibling.  Analogous to eliminating
        empty basic blocks in a CFG.
  4.2b  Trigger classification — assign TriggerKind to each surviving
        region based on heading text and body content.  Moved here from
        Stage 3 because trigger inference benefits from knowing which
        regions survived merging and what stmts they contain.
  4.2c  Skeleton — create one FunctionDef per surviving region.
"""

from __future__ import annotations

import re

from ..types import (
    FunctionDef,
    ProcedureRegion,
    RoughContract,
    SkillSummary,
    Stmt,
    TriggerKind,
)
from .types import RegionStmtIR


def _rewrite_stmt_ids(stmts: list[Stmt], prefix: str) -> list[Stmt]:
    """Rewrite stmt ids to be globally unique (PRD: StmtId = globally unique)."""
    out: list[Stmt] = []
    for s in stmts:
        new_id = f"{prefix}_{s.id}"  # type: ignore[union-attr]
        kind = getattr(s, "kind", "SNote")
        if kind == "SIf":
            s = s.model_copy(  # type: ignore[union-attr]
                update={
                    "id": new_id,
                    "then_body": _rewrite_stmt_ids(s.then_body, prefix),  # type: ignore[union-attr]
                    "else_body": _rewrite_stmt_ids(s.else_body, prefix),  # type: ignore[union-attr]
                }
            )
        elif kind == "SWhile":
            s = s.model_copy(  # type: ignore[union-attr]
                update={"id": new_id, "body": _rewrite_stmt_ids(s.body, prefix)}  # type: ignore[union-attr]
            )
        elif kind == "SForEach":
            s = s.model_copy(  # type: ignore[union-attr]
                update={"id": new_id, "body": _rewrite_stmt_ids(s.body, prefix)}  # type: ignore[union-attr]
            )
        elif kind == "STry":
            s = s.model_copy(  # type: ignore[union-attr]
                update={
                    "id": new_id,
                    "body": _rewrite_stmt_ids(s.body, prefix),  # type: ignore[union-attr]
                    "except_body": _rewrite_stmt_ids(s.except_body, prefix),  # type: ignore[union-attr]
                }
            )
        else:
            s = s.model_copy(update={"id": new_id})  # type: ignore[union-attr]
        out.append(s)
    return out

_SLUG_RE = re.compile(r"[^a-z0-9]+", re.IGNORECASE)

# ---------------------------------------------------------------------------
# Trigger classification (Pass 4.2b)
# ---------------------------------------------------------------------------

_TRIGGER_PATTERNS: list[tuple[re.Pattern[str], TriggerKind]] = [
    # Temporal triggers
    (re.compile(r"on\s+session\s+start|on\s+first\s+activation|startup|initializ", re.I), "temporal.init"),
    (re.compile(r"on\s+(?:every\s+)?heartbeat|heartbeat\s+loop|polling\s+loop", re.I), "temporal.periodic"),
    (re.compile(r"\bcron\b|\bschedul|\btimer\b", re.I), "temporal.cron"),
    # Data triggers
    (re.compile(
        r"on\s+(?:every\s+)?message"
        r"|direct\s+messages?"
        r"|responding\s+to\s+(?:dms?|messages?)"
        r"|inbound\s+(?:message|dm)",
        re.I,
    ), "data.message"),
    (re.compile(r"\bwebhooks?\b", re.I), "data.webhook"),
    (re.compile(r"\btriggers?\b|\bwhen\s+to\s+(?:use|activate)", re.I), "data.intent"),
    # Procedural triggers
    (re.compile(r"\bworkflow\b|\bsteps\b|\bprocedure\b", re.I), "procedural.workflow"),
]


def _classify_trigger(name_hint: str) -> TriggerKind:
    """Classify a region's trigger from its heading text."""
    for pattern, kind in _TRIGGER_PATTERNS:
        if pattern.search(name_hint):
            return kind
    return "unknown"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _make_func_name(hint: str, idx: int) -> str:
    slug = _SLUG_RE.sub("_", hint).strip("_").lower()
    if not slug:
        slug = "unnamed"
    return f"fn_{idx}_{slug[:60]}"


def _has_semantic_content(stmts: list[Stmt]) -> bool:
    """Return True if the stmt list contains anything beyond SNote."""
    return any(s.kind != "SNote" for s in stmts)  # type: ignore[union-attr]


# ---------------------------------------------------------------------------
# Pass 4.2a: Merge empty regions
# ---------------------------------------------------------------------------


def _merge_empty_regions(
    regions: list[ProcedureRegion],
    region_irs: list[RegionStmtIR],
) -> tuple[list[ProcedureRegion], list[RegionStmtIR]]:
    """Absorb heading-only regions into their next non-empty sibling."""
    ir_by_region = {ir.region_id: ir for ir in region_irs}

    is_empty = []
    for region in regions:
        ir = ir_by_region.get(region.id)
        stmts = ir.stmts if ir else []
        is_empty.append(not _has_semantic_content(stmts))

    n = len(regions)
    if n == 0:
        return regions, region_irs

    merge_into: list[int | None] = [None] * n
    for i in range(n):
        if not is_empty[i]:
            continue
        for j in range(i + 1, n):
            if not is_empty[j]:
                merge_into[i] = j
                break
        if merge_into[i] is None:
            for j in range(i - 1, -1, -1):
                if not is_empty[j]:
                    merge_into[i] = j
                    break

    merged_stmts: dict[int, list[Stmt]] = {}
    merged_blocks: dict[int, list[str]] = {}
    for i in range(n):
        if is_empty[i] and merge_into[i] is not None:
            continue
        merged_stmts[i] = []
        merged_blocks[i] = []

    for i in range(n):
        ir = ir_by_region.get(regions[i].id)
        stmts = list(ir.stmts) if ir else []
        blocks = list(ir.supporting_blocks) if ir else []

        if is_empty[i] and merge_into[i] is not None:
            target = merge_into[i]
            if target > i:
                merged_stmts.setdefault(target, [])
                merged_blocks.setdefault(target, [])
                merged_stmts[target] = stmts + merged_stmts[target]
                merged_blocks[target] = blocks + merged_blocks[target]
            else:
                merged_stmts.setdefault(target, [])
                merged_blocks.setdefault(target, [])
                merged_stmts[target].extend(stmts)
                merged_blocks[target].extend(blocks)
        else:
            merged_stmts.setdefault(i, [])
            merged_blocks.setdefault(i, [])
            merged_stmts[i].extend(stmts)
            merged_blocks[i].extend(blocks)

    out_regions: list[ProcedureRegion] = []
    out_irs: list[RegionStmtIR] = []
    for i in sorted(merged_stmts.keys()):
        out_regions.append(regions[i])
        out_irs.append(RegionStmtIR(
            region_id=regions[i].id,
            stmts=merged_stmts[i],
            supporting_blocks=merged_blocks[i],
        ))

    return out_regions, out_irs


# ---------------------------------------------------------------------------
# Pass 4.2b+c: Classify triggers + build skeleton
# ---------------------------------------------------------------------------


def _trigger_from_summary(
    region: ProcedureRegion,
    summary: SkillSummary | None,
) -> TriggerKind:
    """Pass 4.2b: Copy trigger from SkillSummary.functions by anchor_heading_id; else heuristic."""
    if summary and region.anchor_heading_id:
        for fn in summary.functions:
            if fn.anchor_heading_id == region.anchor_heading_id:
                return fn.trigger
    return _classify_trigger(region.name_hint)


def build_skeleton(
    regions: list[ProcedureRegion],
    region_irs: list[RegionStmtIR],
    summary: SkillSummary | None = None,
) -> RoughContract:
    """Merge empty regions (4.2a), assign triggers from SkillSummary or heuristic (4.2b), build one FunctionDef per survivor (4.2c)."""
    regions, region_irs = _merge_empty_regions(regions, region_irs)
    ir_by_region = {ir.region_id: ir for ir in region_irs}

    functions: list[FunctionDef] = []
    for idx, region in enumerate(regions):
        ir = ir_by_region.get(region.id)
        raw_body = ir.stmts if ir else []
        func_id = f"f_{idx}"
        body = _rewrite_stmt_ids(raw_body, func_id)  # PRD: StmtId globally unique
        trigger = _trigger_from_summary(region, summary)
        functions.append(FunctionDef(
            id=func_id,
            name=_make_func_name(region.name_hint, idx),
            trigger=trigger,
            params=[],
            body=body,
            origin_region=region.id,
        ))

    return RoughContract(
        phase="rough",
        globals=[],
        consts=[],
        functions=functions,
    )
