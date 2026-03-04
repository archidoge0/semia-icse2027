"""Stage 1 data types: InlinedSkill and FileEntry."""

from __future__ import annotations

from pydantic import BaseModel


class FileEntry(BaseModel):
    path: str
    size_bytes: int
    line_count: int
    language: str
    disposition: str  # "inlined_at_reference" | "inlined_as_reference" | "appended" | "excluded"


class InlinedSkill(BaseModel):
    skill_id: str
    front_matter: dict
    enriched_md: str
    source_hash: str
    file_inventory: list[FileEntry]
