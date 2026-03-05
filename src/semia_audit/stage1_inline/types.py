"""Stage 1 types: InlinedSkill, FileEntry, SourceMapEntry, and helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from pydantic import BaseModel, Field


class FileEntry(BaseModel):
    """One file in the skill directory inventory."""

    path: str
    size_bytes: int
    line_count: int
    language: str
    disposition: Literal[
        "pending",
        "inlined_at_reference",
        "appended",
        "excluded",
    ]


class SourceMapEntry(BaseModel):
    """Maps a contiguous line range in ``enriched_md`` to an original file."""

    enriched_line_start: int
    enriched_line_end: int
    source_file: str
    source_line_start: int
    source_line_end: int


class InlinedSkill(BaseModel):
    """Output of Stage 1 — a skill directory merged into one document."""

    skill_id: str
    front_matter: dict[str, Any] = Field(default_factory=dict)
    enriched_md: str
    source_map: list[SourceMapEntry]
    source_hash: str
    file_inventory: list[FileEntry]


# ---------------------------------------------------------------------------
# Internal helpers shared across Stage 1 passes
# ---------------------------------------------------------------------------


@dataclass
class AttributedLine:
    """A text line tagged with its provenance.

    ``source_line == 0`` means synthetic / generated content (markers, headers).
    """

    text: str
    source_file: str
    source_line: int


def alines_to_enriched(
    alines: list[AttributedLine],
) -> tuple[str, list[SourceMapEntry]]:
    """Merge attributed lines into ``enriched_md`` text and ``source_map``.

    Consecutive lines from the same file with sequential source-line numbers
    are coalesced into a single ``SourceMapEntry``.
    """
    if not alines:
        return "", []

    source_map: list[SourceMapEntry] = []
    i = 0
    while i < len(alines):
        j = i + 1
        while j < len(alines):
            same_file = alines[j].source_file == alines[i].source_file
            if not same_file:
                break
            if alines[i].source_line == 0:
                if alines[j].source_line == 0:
                    j += 1
                else:
                    break
            else:
                if alines[j].source_line == alines[j - 1].source_line + 1:
                    j += 1
                else:
                    break

        source_map.append(
            SourceMapEntry(
                enriched_line_start=i + 1,
                enriched_line_end=j,
                source_file=alines[i].source_file,
                source_line_start=alines[i].source_line,
                source_line_end=alines[j - 1].source_line,
            )
        )
        i = j

    text = "\n".join(al.text for al in alines)
    if alines:
        text += "\n"
    return text, source_map
