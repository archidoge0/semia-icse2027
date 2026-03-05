"""Pass 1.6 — Assemble and emit ``InlinedSkill``."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from .types import FileEntry, InlinedSkill, SourceMapEntry


def compute_source_hash(
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> str:
    """SHA-256 of the sorted concatenation of all non-excluded file contents."""
    hasher = hashlib.sha256()
    for fe in sorted(file_inventory, key=lambda f: f.path):
        if fe.disposition == "excluded":
            continue
        fp = skill_dir / fe.path
        if fp.exists():
            try:
                hasher.update(fp.read_bytes())
            except Exception:
                pass
    return hasher.hexdigest()


def build_inlined_skill(
    *,
    skill_id: str,
    front_matter: dict[str, Any],
    enriched_md: str,
    source_map: list[SourceMapEntry],
    source_hash: str,
    file_inventory: list[FileEntry],
) -> InlinedSkill:
    return InlinedSkill(
        skill_id=skill_id,
        front_matter=front_matter,
        enriched_md=enriched_md,
        source_map=source_map,
        source_hash=source_hash,
        file_inventory=file_inventory,
    )


def emit_inlined_skill(
    inlined: InlinedSkill,
    output_dir: Path,
) -> Path:
    """Write ``InlinedSkill`` JSON to ``output_dir/{owner}__{slug}.json``."""
    owner, slug = inlined.skill_id.split("/", 1)
    out_path = output_dir / f"{owner}__{slug}.json"
    payload = json.dumps(inlined.model_dump(), indent=2, ensure_ascii=False)
    payload = payload.encode("utf-8", errors="replace").decode("utf-8")
    out_path.write_text(payload + "\n", encoding="utf-8")
    return out_path
