"""Pass 2.2 — Linearize a marko Document AST into a BlockStream.

Walks the AST in document order (preorder DFS), assigns each block a unique
``BlockId``, computes ``Span`` via sequential cursor-based line tracking, and
maintains a heading stack for the ``path`` (section ancestry).

Analogous to flattening a CST into a linear token stream with scope
annotations.
"""

from __future__ import annotations

import hashlib
import re

from ..types import Block, BlockId, BlockKind, BlockStream, BlockStreamItem, HeadingKey, Span
from ..stage1_inline.types import SourceMapEntry


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _node_type(node: object) -> str:
    return type(node).__name__


def _extract_text(node: object) -> str:
    """Recursively extract plain text from a marko inline tree."""
    if isinstance(node, str):
        return node
    ntype = _node_type(node)
    if ntype in ("LineBreak", "SoftBreak"):
        return "\n"
    children = getattr(node, "children", None)
    if children is None:
        return ""
    if isinstance(children, str):
        return children
    if isinstance(children, list):
        return "".join(_extract_text(c) for c in children)
    return ""


def _content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()[:8]


def _normalize_heading_title(title: str) -> str:
    """PRD §3.5: strip markdown, collapse whitespace, lower, remove leading numbering and emoji."""
    if not title:
        return ""
    s = title.strip()
    # Remove markdown links but keep link text: [text](url) -> text
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    # Remove emphasis: *x* _x_ **x**
    s = re.sub(r"\*+([^*]*)\*+", r"\1", s)
    s = re.sub(r"_+([^_]*)_+", r"\1", s)
    # Remove code spans: `x` -> x
    s = re.sub(r"`([^`]*)`", r"\1", s)
    # Collapse whitespace
    s = re.sub(r"\s+", " ", s).strip()
    # Lowercase
    s = s.lower()
    # Remove leading numbering: 1. 1) 1)
    s = re.sub(r"^\s*\d+[.)]\s*", "", s).strip()
    # Remove emoji (common ranges)
    s = re.sub(r"[\u2600-\u27BF\U0001F300-\U0001F9FF]", "", s).strip()
    return s


def _heading_id(normalized_title: str, level: int, line_start: int) -> str:
    """PRD §3.5: deterministic HeadingId = sha1(normalize(title) + str(level) + str(span.line_start))."""
    payload = f"{normalized_title}{level}{line_start}"
    return hashlib.sha1(payload.encode("utf-8", errors="replace")).hexdigest()


def _resolve_source(
    source_map: list[SourceMapEntry],
    line: int,
) -> dict[str, object]:
    """Look up original file + line for an ``enriched_md`` line number."""
    for entry in source_map:
        if entry.enriched_line_start <= line <= entry.enriched_line_end:
            offset = line - entry.enriched_line_start
            return {
                "source_file": entry.source_file,
                "source_line_start": entry.source_line_start + offset,
                "source_line_end": entry.source_line_start + offset,
            }
    return {}


# ---------------------------------------------------------------------------
# Cursor-based line tracker
# ---------------------------------------------------------------------------

class _LineTracker:
    """Sequential cursor over ``enriched_md`` lines."""

    def __init__(self, lines: list[str], offset: int = 0) -> None:
        self.lines = lines
        self.offset = offset  # lines before the parseable region (front matter)
        self.cursor = 0

    @property
    def current_line(self) -> int:
        """1-based line number in ``enriched_md``."""
        return self.cursor + self.offset + 1

    def advance(self, n: int = 1) -> None:
        self.cursor += n

    def peek(self, ahead: int = 0) -> str | None:
        idx = self.cursor + ahead
        if 0 <= idx < len(self.lines):
            return self.lines[idx]
        return None

    @property
    def exhausted(self) -> bool:
        return self.cursor >= len(self.lines)


# ---------------------------------------------------------------------------
# Block-specific line-counting helpers (operate on the tracker text)
# ---------------------------------------------------------------------------

def _count_fenced_lines(tracker: _LineTracker) -> int:
    """Number of source lines consumed by a fenced code block at cursor."""
    first = tracker.peek()
    if first is None:
        return 1
    stripped = first.lstrip()
    fence_char = stripped[0] if stripped and stripped[0] in ("`", "~") else "`"
    fence_len = 0
    for ch in stripped:
        if ch == fence_char:
            fence_len += 1
        else:
            break
    if fence_len < 3:
        return 1

    count = 1
    idx = tracker.cursor + 1
    while idx < len(tracker.lines):
        count += 1
        line = tracker.lines[idx].strip()
        if (
            len(line) >= fence_len
            and line[:fence_len] == fence_char * fence_len
            and all(c == fence_char for c in line)
        ):
            break
        idx += 1
    return count


def _count_table_lines(tracker: _LineTracker) -> int:
    n = 0
    idx = tracker.cursor
    while idx < len(tracker.lines):
        if "|" in tracker.lines[idx]:
            n += 1
            idx += 1
        else:
            break
    return max(n, 1)


def _count_html_lines(tracker: _LineTracker) -> int:
    first = tracker.peek()
    if first is None:
        return 1
    stripped = first.strip()
    if stripped.startswith("<!--"):
        if "-->" in stripped[4:]:
            return 1
        n = 1
        idx = tracker.cursor + 1
        while idx < len(tracker.lines):
            n += 1
            if "-->" in tracker.lines[idx]:
                break
            idx += 1
        return n
    n = 1
    idx = tracker.cursor + 1
    while idx < len(tracker.lines):
        line = tracker.lines[idx].strip()
        if line == "" or (not line.startswith("<") and not line.startswith(">")):
            break
        n += 1
        idx += 1
    return n


_INDENTED_PREFIX = re.compile(r"^(    |\t)")


def _count_indented_code_lines(tracker: _LineTracker) -> int:
    n = 0
    idx = tracker.cursor
    while idx < len(tracker.lines):
        line = tracker.lines[idx]
        if _INDENTED_PREFIX.match(line) or line.strip() == "":
            n += 1
            idx += 1
        else:
            break
    # Trim trailing blank lines (they belong to the next block)
    while n > 0 and tracker.lines[tracker.cursor + n - 1].strip() == "":
        n -= 1
    return max(n, 1)


# ---------------------------------------------------------------------------
# Main linearizer
# ---------------------------------------------------------------------------

def linearize(
    doc: object,
    full_lines: list[str],
    source_map: list[SourceMapEntry],
    fm_line_count: int,
    stripped_text: str,
) -> BlockStream:
    """Pass 2.2: walk marko AST → ``BlockStream`` (arena + stream)."""
    stripped_lines = stripped_text.splitlines()
    tracker = _LineTracker(stripped_lines, offset=fm_line_count)

    blocks: dict[BlockId, Block] = {}
    stream: list[BlockStreamItem] = []
    # PRD §3.5: every block has non-empty path (at minimum implicit root heading)
    heading_stack: list[HeadingKey] = [HeadingKey(level=0, title="")]
    counter = [0]

    def _next_id() -> BlockId:
        bid = f"b_{counter[0]}"
        counter[0] += 1
        return bid

    def _get_content(start: int, end: int) -> str:
        """Raw text for lines *start*..*end* (1-based inclusive) in enriched_md."""
        return "\n".join(full_lines[start - 1 : end])

    def _make_span(start: int, end: int, content: str) -> Span:
        return Span(
            line_start=start,
            line_end=end,
            content_hash=_content_hash(content),
        )

    # ---- Front-matter block (if present) ----
    if fm_line_count > 0:
        fm_content = _get_content(1, fm_line_count)
        fm_id = _next_id()
        blocks[fm_id] = Block(
            id=fm_id,
            kind="frontmatter",
            span=_make_span(1, fm_line_count, fm_content),
            path=list(heading_stack),
            content=fm_content,
            attrs=_resolve_source(source_map, 1),
        )
        stream.append(BlockStreamItem(
            index=len(stream), block_id=fm_id, depth=0, parent_id=None,
        ))

    # ---- Recursive AST walk ----
    def _process_node(
        node: object,
        depth: int,
        parent_id: BlockId | None,
    ) -> BlockId | None:
        """Process one AST node; return its BlockId (or None if skipped)."""
        ntype = _node_type(node)

        # -- skip unknown / passthrough ---------------------------------
        if ntype == "Document":
            for child in getattr(node, "children", []):
                _process_node(child, depth, parent_id)
            return None

        # -- BlankLine ---------------------------------------------------
        if ntype == "BlankLine":
            start = tracker.current_line
            tracker.advance(1)
            content = _get_content(start, start)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="blank",
                span=_make_span(start, start, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- ThematicBreak -----------------------------------------------
        if ntype == "ThematicBreak":
            start = tracker.current_line
            tracker.advance(1)
            content = _get_content(start, start)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="thematic_break",
                span=_make_span(start, start, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- Heading (ATX) -----------------------------------------------
        if ntype == "Heading":
            start = tracker.current_line
            title = _extract_text(node).replace("\n", " ").strip()
            level: int = getattr(node, "level", 1)
            tracker.advance(1)
            while heading_stack and heading_stack[-1].level >= level:
                heading_stack.pop()
            heading_stack.append(HeadingKey(level=level, title=title))
            content = _get_content(start, start)
            bid = _next_id()
            norm_title = _normalize_heading_title(title)
            hid = _heading_id(norm_title, level, start)
            blocks[bid] = Block(
                id=bid,
                kind="heading",
                span=_make_span(start, start, content),
                path=list(heading_stack),
                content=title,
                attrs={"level": level, "heading_id": hid, **_resolve_source(source_map, start)},
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- SetextHeading -----------------------------------------------
        if ntype == "SetextHeading":
            start = tracker.current_line
            title = _extract_text(node).replace("\n", " ").strip()
            level = getattr(node, "level", 1)
            text_lines = title.count("\n") + 1
            n = text_lines + 1  # content + underline
            tracker.advance(n)
            end = start + n - 1
            while heading_stack and heading_stack[-1].level >= level:
                heading_stack.pop()
            heading_stack.append(HeadingKey(level=level, title=title))
            content = _get_content(start, end)
            bid = _next_id()
            norm_title = _normalize_heading_title(title)
            hid = _heading_id(norm_title, level, start)
            blocks[bid] = Block(
                id=bid,
                kind="heading",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=title,
                attrs={"level": level, "heading_id": hid, **_resolve_source(source_map, start)},
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- FencedCode --------------------------------------------------
        if ntype == "FencedCode":
            start = tracker.current_line
            n = _count_fenced_lines(tracker)
            tracker.advance(n)
            end = start + n - 1
            code_text = _extract_text(node)
            lang = getattr(node, "lang", "") or ""
            content = _get_content(start, end)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="code_fence",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=code_text,
                attrs={"lang": lang, **_resolve_source(source_map, start)},
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- CodeBlock (indented) ----------------------------------------
        if ntype == "CodeBlock":
            start = tracker.current_line
            n = _count_indented_code_lines(tracker)
            tracker.advance(n)
            end = start + n - 1
            code_text = _extract_text(node)
            content = _get_content(start, end)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="code_fence",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=code_text,
                attrs={"lang": "", **_resolve_source(source_map, start)},
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- Paragraph ---------------------------------------------------
        if ntype == "Paragraph":
            start = tracker.current_line
            para_text = _extract_text(node)
            n_from_text = para_text.count("\n") + 1
            # Cross-check against actual text for robustness
            n_actual = 0
            idx = tracker.cursor
            while idx < len(tracker.lines) and tracker.lines[idx].strip() != "":
                n_actual += 1
                idx += 1
            n = max(n_from_text, n_actual) if n_actual > 0 else n_from_text
            tracker.advance(n)
            end = start + n - 1
            content = _get_content(start, end)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="paragraph",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- Quote -------------------------------------------------------
        if ntype == "Quote":
            start = tracker.current_line
            bid = _next_id()
            # Reserve stream slot (preorder: parent before children)
            stream_slot = len(stream)
            stream.append(BlockStreamItem(
                index=stream_slot, block_id=bid, depth=depth, parent_id=parent_id,
            ))
            child_ids: list[BlockId] = []
            for child in getattr(node, "children", []):
                cid = _process_node(child, depth + 1, bid)
                if cid is not None:
                    child_ids.append(cid)
            end = max(tracker.current_line - 1, start)
            content = _get_content(start, end)
            blocks[bid] = Block(
                id=bid,
                kind="quote",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
                children=child_ids,
            )
            return bid

        # -- List --------------------------------------------------------
        if ntype == "List":
            start = tracker.current_line
            bid = _next_id()
            ordered = getattr(node, "ordered", False)
            stream_slot = len(stream)
            stream.append(BlockStreamItem(
                index=stream_slot, block_id=bid, depth=depth, parent_id=parent_id,
            ))
            child_ids = []
            for child in getattr(node, "children", []):
                cid = _process_node(child, depth + 1, bid)
                if cid is not None:
                    child_ids.append(cid)
            end = max(tracker.current_line - 1, start)
            content = _get_content(start, end)
            blocks[bid] = Block(
                id=bid,
                kind="list",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=None,
                attrs={"ordered": ordered, **_resolve_source(source_map, start)},
                children=child_ids,
            )
            return bid

        # -- ListItem ----------------------------------------------------
        if ntype == "ListItem":
            start = tracker.current_line
            bid = _next_id()
            stream_slot = len(stream)
            stream.append(BlockStreamItem(
                index=stream_slot, block_id=bid, depth=depth, parent_id=parent_id,
            ))
            child_ids = []
            for child in getattr(node, "children", []):
                cid = _process_node(child, depth + 1, bid)
                if cid is not None:
                    child_ids.append(cid)
            end = max(tracker.current_line - 1, start)
            content = _get_content(start, end)
            blocks[bid] = Block(
                id=bid,
                kind="list_item",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
                children=child_ids,
            )
            return bid

        # -- Table -------------------------------------------------------
        if ntype == "Table":
            start = tracker.current_line
            n = _count_table_lines(tracker)
            tracker.advance(n)
            end = start + n - 1
            content = _get_content(start, end)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="table",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- HTMLBlock (PRD §3.5: preserve as html_block for security) ------
        if ntype == "HTMLBlock":
            start = tracker.current_line
            n = _count_html_lines(tracker)
            tracker.advance(n)
            end = start + n - 1
            content = _get_content(start, end)
            bid = _next_id()
            blocks[bid] = Block(
                id=bid,
                kind="html_block",
                span=_make_span(start, end, content),
                path=list(heading_stack),
                content=content,
                attrs=_resolve_source(source_map, start),
            )
            stream.append(BlockStreamItem(
                index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
            ))
            return bid

        # -- LinkRefDef (skip, metadata) ---------------------------------
        if ntype == "LinkRefDef":
            tracker.advance(1)
            return None

        # -- Fallback: treat as paragraph --------------------------------
        start = tracker.current_line
        n = 0
        idx = tracker.cursor
        while idx < len(tracker.lines) and tracker.lines[idx].strip() != "":
            n += 1
            idx += 1
        n = max(n, 1)
        tracker.advance(n)
        end = start + n - 1
        content = _get_content(start, end)
        bid = _next_id()
        blocks[bid] = Block(
            id=bid,
            kind="paragraph",
            span=_make_span(start, end, content),
            path=list(heading_stack),
            content=content,
            attrs=_resolve_source(source_map, start),
        )
        stream.append(BlockStreamItem(
            index=len(stream), block_id=bid, depth=depth, parent_id=parent_id,
        ))
        return bid

    # ---- kick off walk ----
    for child in getattr(doc, "children", []):
        _process_node(child, 0, None)

    return BlockStream(blocks=blocks, stream=stream)
