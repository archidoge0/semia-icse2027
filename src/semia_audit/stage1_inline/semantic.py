"""Semantic unit extraction from inlined markdown.

Walks the marko AST and collects one unit per leaf-level content block.
See docs/semia_audit/stage1/overview.md § Semantic Unit Extraction for the
authoritative spec.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

import marko
import marko.block as block
from marko import Markdown

_GFM = Markdown(extensions=["gfm"])

_FM_FENCE = re.compile(r"^---\s*$")


@dataclass
class _SemanticUnit:
    unit_type: str
    text: str
    line_start: int
    line_end: int


_INLINED_HEADING_RE = re.compile(r"^##\s+\[Inlined Source Files\]", re.MULTILINE)


def extract_semantic_units(skill_id: str, source: str) -> dict:
    """Return the semantic-units JSON structure as a plain dict.

    Only parses the SKILL document portion — everything before the
    ``## [Inlined Source Files]`` heading is considered.  Inlined source
    code is intentionally excluded from semantic units.
    """
    doc_source = _truncate_before_inlined(source)
    body, fm_offset = _strip_front_matter(doc_source)
    doc = _GFM.parse(body)
    lines = doc_source.splitlines()

    units: list[_SemanticUnit] = []
    _walk(doc, units)

    resolved = _resolve_lines(units, lines, fm_offset)

    return {
        "skill_id": skill_id,
        "total_units": len(resolved),
        "units": [
            {
                "id": i,
                "type": u.unit_type,
                "text": u.text,
                "line_start": u.line_start,
                "line_end": u.line_end,
            }
            for i, u in enumerate(resolved)
        ],
    }


# ---------------------------------------------------------------------------
# Truncate before inlined source files
# ---------------------------------------------------------------------------

def _truncate_before_inlined(source: str) -> str:
    """Return only the SKILL document portion, before inlined source code."""
    m = _INLINED_HEADING_RE.search(source)
    if m:
        return source[: m.start()].rstrip() + "\n"
    return source


# ---------------------------------------------------------------------------
# Front-matter stripping
# ---------------------------------------------------------------------------

def _strip_front_matter(source: str) -> tuple[str, int]:
    """Strip YAML front matter and return (body, number_of_fm_lines)."""
    src_lines = source.splitlines(keepends=True)
    if not src_lines or not _FM_FENCE.match(src_lines[0]):
        return source, 0
    for i in range(1, len(src_lines)):
        if _FM_FENCE.match(src_lines[i]):
            return "".join(src_lines[i + 1 :]), i + 1
    return source, 0


# ---------------------------------------------------------------------------
# AST walking
# ---------------------------------------------------------------------------

def _get_text(node: object) -> str:
    """Recursively extract raw text from an AST node."""
    children = getattr(node, "children", None)
    if isinstance(children, str):
        return children
    if isinstance(children, list):
        return "".join(_get_text(c) for c in children)
    return ""


def _has_nested_list(node: object) -> bool:
    children = getattr(node, "children", None)
    if not isinstance(children, list):
        return False
    for child in children:
        if isinstance(child, block.List):
            return True
    return False


def _walk(node: object, units: list[_SemanticUnit]) -> None:
    _walk_inner(node, units, inside_list_item=False)


def _walk_inner(
    node: object,
    units: list[_SemanticUnit],
    *,
    inside_list_item: bool,
) -> None:
    from marko.ext.gfm.elements import Table, TableRow

    if isinstance(node, block.Heading):
        text = _get_text(node).strip()
        if text:
            units.append(_SemanticUnit("heading", text, 0, 0))
        return

    if isinstance(node, block.ThematicBreak):
        return

    if isinstance(node, block.BlankLine):
        return

    if isinstance(node, block.Paragraph):
        if inside_list_item:
            return
        units.append(_SemanticUnit("paragraph", _get_text(node).strip(), 0, 0))
        return

    if isinstance(node, block.ListItem):
        if _has_nested_list(node):
            for child in getattr(node, "children", []):
                if isinstance(child, block.List):
                    _walk_inner(child, units, inside_list_item=False)
        else:
            units.append(
                _SemanticUnit("list_item", _get_text(node).strip(), 0, 0)
            )
        return

    if isinstance(node, block.List):
        for child in getattr(node, "children", []):
            _walk_inner(child, units, inside_list_item=True)
        return

    if isinstance(node, Table):
        for child in getattr(node, "children", []):
            if isinstance(child, TableRow):
                cells = getattr(child, "children", [])
                text = " | ".join(_get_text(c).strip() for c in cells)
                units.append(_SemanticUnit("table_row", text, 0, 0))
        return

    if isinstance(node, block.Quote):
        units.append(_SemanticUnit("blockquote", _get_text(node).strip(), 0, 0))
        return

    if isinstance(node, (block.FencedCode, block.CodeBlock)):
        # Split fenced code blocks by non-empty lines into individual units
        raw = _get_text(node).rstrip("\n")
        lines = [ln for ln in raw.splitlines() if ln.strip()]
        if len(lines) <= 1:
            units.append(_SemanticUnit("fenced_code", raw.strip(), 0, 0))
        else:
            for ln in lines:
                units.append(_SemanticUnit("fenced_code", ln.strip(), 0, 0))
        return

    children = getattr(node, "children", None)
    if isinstance(children, list):
        for child in children:
            _walk_inner(child, units, inside_list_item=inside_list_item)


# ---------------------------------------------------------------------------
# Line-number resolution
# ---------------------------------------------------------------------------

_MD_LINK_RE = re.compile(r"\(https?://[^\)]*\)")
_STRIP_MD_RE = re.compile(r"[*_`#>|~\[\]]")


def _strip_md(s: str) -> str:
    s = _MD_LINK_RE.sub("", s)
    return _STRIP_MD_RE.sub("", s)


def _resolve_lines(
    units: list[_SemanticUnit],
    lines: list[str],
    fm_offset: int,
) -> list[_SemanticUnit]:
    """Assign 1-indexed line_start / line_end by sequential forward search."""
    stripped_lines = [_strip_md(ln) for ln in lines]
    cursor = fm_offset
    resolved: list[_SemanticUnit] = []

    for unit in units:
        needle = unit.text.strip()
        if not needle:
            continue

        first_line_text = _strip_md(needle.split("\n", 1)[0])
        found = False

        for i in range(cursor, len(stripped_lines)):
            if first_line_text and first_line_text in stripped_lines[i]:
                line_start = i + 1
                unit_lines = needle.count("\n") + 1
                line_end = line_start + unit_lines - 1

                resolved.append(
                    _SemanticUnit(
                        unit.unit_type,
                        unit.text,
                        line_start,
                        min(line_end, len(lines)),
                    )
                )
                cursor = i + 1
                found = True
                break

        if not found:
            resolved.append(
                _SemanticUnit(unit.unit_type, unit.text, 0, 0)
            )

    return resolved
