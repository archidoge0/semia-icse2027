"""Pass 1.6 — Assemble and emit ``InlinedSkill``."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

from .types import FileEntry, InlinedSkill, SourceMapEntry


def compute_source_hash(
    skill_dir: Path,
    file_inventory: list[FileEntry],
) -> str:
    """SHA-256 of the sorted concatenation of all source file contents."""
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


def _copy_source_files(
    skill_dir: Path,
    file_inventory: list[FileEntry],
    dest_dir: Path,
) -> None:
    """Copy non-markdown source files to the output bundle."""
    for fe in file_inventory:
        if fe.disposition != "copied":
            continue
        src = skill_dir / fe.path
        dst = dest_dir / fe.path
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def emit_inlined_skill(
    inlined: InlinedSkill,
    enriched_md: str,
    output_dir: Path,
    skill_dir: Path,
) -> tuple[Path, Path]:
    """Write markdown artifact + metadata JSON + copied source files."""
    owner, slug = inlined.skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    md_dir = output_dir / stem
    md_dir.mkdir(parents=True, exist_ok=True)
    md_path = md_dir / "stage1_SKILLS_INLINED.md"
    md_path.write_text(enriched_md, encoding="utf-8")

    out_path = md_dir / "stage1_metadata.json"
    payload = json.dumps(inlined.model_dump(), indent=2, ensure_ascii=False)
    payload = payload.encode("utf-8", errors="replace").decode("utf-8")
    out_path.write_text(payload + "\n", encoding="utf-8")

    _copy_source_files(skill_dir, inlined.file_inventory, md_dir)

    return md_path, out_path
