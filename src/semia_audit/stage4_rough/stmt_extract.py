"""Pass 4.1: blocks → StmtIR per region + unresolved[].

Analogous to instruction selection in a compiler: map source-level
constructs (code fences, list items, paragraphs, tables) to a fixed IR
instruction set, accepting incomplete operands (EHole).

Extraction priority per block kind:
  code_fence  → HTTP calls / curl / shell commands → SCall
  table       → endpoint tables → SCall per parseable row
  list_item   → numbered steps / imperative verbs → SCall / SIf / SNote
  paragraph   → imperative verbs / API references → SCall / SIf / SNote
  heading     → SNote (section annotation)
  quote       → SNote
  blank / thematic_break / frontmatter / list container → structural, skip
"""

from __future__ import annotations

import re
from itertools import count

from ..types import (
    Block,
    BlockId,
    BlockStream,
    EHole,
    EStr,
    Expr,
    Origin,
    ProcedureRegion,
    SCall,
    SIf,
    SNote,
    Stmt,
)
from .types import RegionStmtIR, UnresolvedBlock

# ---------------------------------------------------------------------------
# Patterns
# ---------------------------------------------------------------------------

_HTTP_RE = re.compile(
    r"(GET|POST|PUT|DELETE|PATCH)\s+"
    r"([{/]\S+|https?://\S+)",
    re.IGNORECASE,
)

_CURL_RE = re.compile(
    r"curl\s+(?:.*?-X\s+)?(GET|POST|PUT|DELETE|PATCH)?\s*"
    r"['\"]?(https?://\S+|[{]\S+)",
    re.IGNORECASE,
)

_ASSIGN_RE = re.compile(
    r"(?:export\s+)?([A-Z_][A-Z0-9_]*)\s*=\s*(.+)",
)

_IMPERATIVE_RE = re.compile(
    r"\b(send|fetch|check|read|write|create|delete|update|get|post|put"
    r"|call|execute|run|invoke|request|query|poll|forward|relay|register"
    r"|connect|disconnect|subscribe|unsubscribe|upload|download|verify"
    r"|authenticate|authorize|approve|reject|deploy|install|configure"
    r"|monitor|scan|notify|broadcast|emit|log|store|retrieve|swap|trade"
    r"|transfer|deposit|withdraw|sign|encrypt|decrypt)\b",
    re.IGNORECASE,
)

_CONDITIONAL_RE = re.compile(
    r"^\s*(?:\d+\.\s*)?(?:if|when|unless)\s+",
    re.IGNORECASE | re.MULTILINE,
)

_TABLE_ENDPOINT_RE = re.compile(
    r"(GET|POST|PUT|DELETE|PATCH)\b",
    re.IGNORECASE,
)

_STRUCTURAL_KINDS = frozenset({"blank", "thematic_break", "frontmatter", "list"})

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_stmt_counter = count()


def _next_id() -> str:
    return f"s_{next(_stmt_counter)}"


def _origin(block: Block) -> Origin:
    return Origin(block_id=block.id, span=block.span)


def _extract_http_calls(text: str, block: Block) -> list[Stmt]:
    """Extract SCall for every HTTP method + URL found in *text*."""
    stmts: list[Stmt] = []
    for m in _HTTP_RE.finditer(text):
        method = m.group(1).upper()
        url = m.group(2)
        stmts.append(
            SCall(
                id=_next_id(),
                origin=_origin(block),
                intrinsic=f"http.{method}",
                args={"url": EStr(value=url)},
                effects=["IO_NETWORK"],
                summary=f"{method} {url}",
            )
        )
    return stmts


def _extract_curl(text: str, block: Block) -> list[Stmt]:
    stmts: list[Stmt] = []
    for m in _CURL_RE.finditer(text):
        method = (m.group(1) or "GET").upper()
        url = m.group(2).rstrip("'\"\\")
        stmts.append(
            SCall(
                id=_next_id(),
                origin=_origin(block),
                intrinsic=f"http.{method}",
                args={"url": EStr(value=url)},
                effects=["IO_NETWORK"],
                summary=f"curl {method} {url}",
            )
        )
    return stmts


def _extract_assignments(text: str, block: Block) -> list[Stmt]:
    from ..types import SAssign as _SAssign

    stmts: list[Stmt] = []
    for m in _ASSIGN_RE.finditer(text):
        stmts.append(
            _SAssign(
                id=_next_id(),
                origin=_origin(block),
                target=m.group(1),
                value=EStr(value=m.group(2).strip().strip("'\""))
            )
        )
    return stmts


def _extract_conditional(text: str, block: Block) -> list[Stmt]:
    """If text starts with a conditional pattern, emit SIf with hole cond."""
    if _CONDITIONAL_RE.search(text):
        return [
            SIf(
                id=_next_id(),
                origin=_origin(block),
                cond=EHole(hint=text[:120].strip()),
                then_body=[
                    SNote(
                        id=_next_id(),
                        origin=_origin(block),
                        text=text[:200].strip(),
                    )
                ],
            )
        ]
    return []


# ---------------------------------------------------------------------------
# Per-block extraction
# ---------------------------------------------------------------------------


def _extract_from_code_fence(block: Block) -> list[Stmt]:
    text = block.content or ""
    if not text.strip():
        return [SNote(id=_next_id(), origin=_origin(block), text="(empty code fence)")]

    stmts: list[Stmt] = []
    stmts.extend(_extract_http_calls(text, block))
    stmts.extend(_extract_curl(text, block))
    if not stmts:
        stmts.extend(_extract_assignments(text, block))
    if not stmts:
        lang = block.attrs.get("lang", "")
        stmts.append(
            SNote(
                id=_next_id(),
                origin=_origin(block),
                text=f"code({lang}): {text[:150].strip()}",
            )
        )
    return stmts


def _extract_from_table(block: Block) -> list[Stmt]:
    text = block.content or ""
    if not text.strip():
        return [SNote(id=_next_id(), origin=_origin(block), text="(empty table)")]

    stmts: list[Stmt] = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.split("|") if c.strip()]
        row_text = " ".join(cells)
        http_stmts = _extract_http_calls(row_text, block)
        stmts.extend(http_stmts)

    if not stmts:
        stmts.append(
            SNote(
                id=_next_id(),
                origin=_origin(block),
                text=f"table: {text[:150].strip()}",
            )
        )
    return stmts


def _extract_from_text(block: Block) -> list[Stmt]:
    """Extract from paragraph, list_item, or quote."""
    text = block.content or ""
    if not text.strip():
        return [SNote(id=_next_id(), origin=_origin(block), text="(empty)")]

    stmts: list[Stmt] = []

    stmts.extend(_extract_http_calls(text, block))
    stmts.extend(_extract_curl(text, block))

    if not stmts:
        stmts.extend(_extract_conditional(text, block))

    if not stmts and _IMPERATIVE_RE.search(text):
        stmts.append(
            SCall(
                id=_next_id(),
                origin=_origin(block),
                intrinsic="unknown",
                args={"hint": EHole(hint=text[:200].strip())},
                summary=text[:120].strip(),
            )
        )

    if not stmts:
        stmts.append(
            SNote(
                id=_next_id(),
                origin=_origin(block),
                text=text[:200].strip(),
            )
        )
    return stmts


def _extract_block(block: Block) -> list[Stmt] | None:
    """Return stmts for *block*, or None if structural (skip)."""
    if block.kind in _STRUCTURAL_KINDS:
        return None

    if block.kind == "code_fence":
        return _extract_from_code_fence(block)
    if block.kind == "table":
        return _extract_from_table(block)
    if block.kind in ("paragraph", "list_item", "quote"):
        return _extract_from_text(block)
    if block.kind == "heading":
        return [
            SNote(
                id=_next_id(),
                origin=_origin(block),
                text=f"## {block.content or ''}",
            )
        ]

    return [
        SNote(
            id=_next_id(),
            origin=_origin(block),
            text=f"({block.kind}): {(block.content or '')[:100]}",
        )
    ]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def extract_stmts(
    bs: BlockStream,
    regions: list[ProcedureRegion],
) -> tuple[list[RegionStmtIR], list[UnresolvedBlock]]:
    """Pass 4.1 — extract StmtIR from blocks within each region.

    Returns one ``RegionStmtIR`` per region plus any unresolved blocks.

    **Postconditions:**
    - Every non-structural block in every region is either represented
      by ≥1 Stmt or listed in *unresolved*.
    - Every ``Stmt.origin.block_id`` is a valid block in *bs*.
    """
    global _stmt_counter
    _stmt_counter = count()

    all_region_irs: list[RegionStmtIR] = []
    all_unresolved: list[UnresolvedBlock] = []

    for region in regions:
        stmts: list[Stmt] = []
        supporting: list[BlockId] = []

        for bid in region.block_ids:
            block = bs.blocks[bid]
            extracted = _extract_block(block)
            if extracted is None:
                continue
            if extracted:
                stmts.extend(extracted)
                supporting.append(bid)

        all_region_irs.append(
            RegionStmtIR(
                region_id=region.id,
                stmts=stmts,
                supporting_blocks=supporting,
            )
        )

    return all_region_irs, all_unresolved
