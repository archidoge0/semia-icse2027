"""Cross-stage types for the semia-audit pipeline.

Types used by two or more stages.  Stage-specific types live in their
respective ``stage*/types.py`` modules.
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

BlockId = str


class Span(BaseModel):
    """Line range (1-based, inclusive) in ``enriched_md`` with content hash."""

    line_start: int
    line_end: int
    content_hash: str


class HeadingKey(BaseModel):
    """Identifies a section heading in the document hierarchy."""

    level: int
    title: str


BlockKind = Literal[
    "heading",
    "paragraph",
    "list",
    "list_item",
    "code_fence",
    "table",
    "quote",
    "thematic_break",
    "frontmatter",
    "blank",
]


class Block(BaseModel):
    """A single structural block in the document."""

    id: BlockId
    kind: BlockKind
    span: Span
    path: list[HeadingKey]
    content: str | None = None
    attrs: dict[str, Any] = Field(default_factory=dict)
    children: list[BlockId] = Field(default_factory=list)


class BlockStreamItem(BaseModel):
    """An entry in the linearized stream with traversal metadata."""

    index: int
    block_id: BlockId
    depth: int
    parent_id: BlockId | None = None


class BlockStream(BaseModel):
    """Arena of blocks plus their linear (preorder) traversal order."""

    blocks: dict[BlockId, Block]
    stream: list[BlockStreamItem]
