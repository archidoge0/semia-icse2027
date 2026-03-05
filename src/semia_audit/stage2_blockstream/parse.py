"""Pass 2.1 — Parse enriched Markdown into a marko Document AST.

Handles YAML front-matter stripping (marko misparses ``---`` as a thematic
break + setext heading) and enables GFM for pipe-table support.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from marko import Markdown

_FM_RE = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*\n", re.DOTALL)


@dataclass
class ParseResult:
    """Output of Pass 2.1."""

    doc: object  # marko Document
    fm_line_count: int
    stripped_text: str
    full_lines: list[str]


def parse_markdown(enriched_md: str) -> ParseResult:
    """Pass 2.1: strip front matter, parse remaining text with marko + GFM."""
    full_lines = enriched_md.splitlines()

    # Detect and strip front matter
    fm_match = _FM_RE.match(enriched_md)
    if fm_match:
        fm_line_count = fm_match.group(0).count("\n")
        stripped = enriched_md[fm_match.end():]
    else:
        fm_line_count = 0
        stripped = enriched_md

    md = Markdown(extensions=["gfm"])
    doc = md.parse(stripped)

    return ParseResult(
        doc=doc,
        fm_line_count=fm_line_count,
        stripped_text=stripped,
        full_lines=full_lines,
    )
