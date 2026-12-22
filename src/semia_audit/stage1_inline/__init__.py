"""Stage 1: Inline Markdown + Semantic Unit Extraction.

Fully deterministic. Starts from the primary skill markdown, appends every
other markdown file in the skill directory, records metadata, and extracts
semantic units from the inlined document. No heuristics, no LLM.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..checkpoint import archive_results, conflict, skill_lock
from .append_unreferenced import append_unreferenced
from .emit import compute_source_hash, emit_inlined_skill
from .file_inventory import build_file_inventory
from .semantic import extract_semantic_units
from .types import AttributedLine, InlinedSkill, alines_to_enriched

SKILLS_ROOT = Path("resources/skills/skills")
SKILL_DOC_CANDIDATES = ("SKILL.md", "skill.md", "SKILLS.md", "skills.md")


def _resolve_skill_doc_path(skill_dir: Path) -> Path:
    """Return the canonical skill document path for a skill directory."""
    for candidate in SKILL_DOC_CANDIDATES:
        path = skill_dir / candidate
        if path.exists():
            return path
    expected = " or ".join(SKILL_DOC_CANDIDATES)
    raise FileNotFoundError(f"No {expected} in {skill_dir}")


def run_stage1(
    skill_id: str,
    output_dir: Path,
    *,
    force: bool = False,
) -> InlinedSkill:
    """Run all Stage 1 passes for a single skill and write the result."""
    skill_dir = SKILLS_ROOT / skill_id
    if not skill_dir.is_dir():
        raise FileNotFoundError(f"Skill directory not found: {skill_dir}")

    # Pass 1.1 — file inventory
    inventory = build_file_inventory(skill_dir)

    # Locate the primary skill document.
    skill_md_path = _resolve_skill_doc_path(skill_dir)

    skill_md = skill_md_path.read_text(encoding="utf-8", errors="replace")

    # Mark the primary skill markdown (and any case-variant duplicates) as already inlined.
    skill_doc_names = {c.lower() for c in SKILL_DOC_CANDIDATES}
    for fe in inventory:
        if fe.path.lower() in skill_doc_names:
            fe.disposition = "inlined"

    # Pass 1.2 — seed attributed lines from the primary skill markdown.
    alines: list[AttributedLine] = [
        AttributedLine(line, skill_md_path.name, i + 1)
        for i, line in enumerate(skill_md.splitlines())
    ]

    # Pass 1.3 — append every remaining markdown file
    alines = append_unreferenced(alines, skill_dir, inventory)

    # Any remaining pending files that weren't handled become appended/inlined_source
    # (append_unreferenced already sets the correct disposition)

    # Build enriched_md + source_map
    enriched_md, source_map = alines_to_enriched(alines)

    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    inlined_md_path = str(output_dir / stem / "stage1_SKILLS_INLINED.md")

    # Pass 1.4 — compute hash, assemble, write
    source_hash = compute_source_hash(skill_dir, inventory)

    inlined = InlinedSkill(
        skill_id=skill_id,
        inlined_md_path=inlined_md_path,
        source_map=source_map,
        source_hash=source_hash,
        file_inventory=inventory,
    )

    # Check the inputs before publishing either file. An all-stage rerun
    # must not replace the document backing an existing synthesis.
    su_result = extract_semantic_units(skill_id, enriched_md)
    folder = output_dir / stem
    su_path = folder / "stage1_semantic_units.json"
    with skill_lock(folder):
        md_path = Path(inlined_md_path)
        meta_path = folder / "stage1_metadata.json"
        if not force and (any(folder.glob("stage1_*")) or any(folder.glob("stage2_*"))
                          or any(folder.glob("stage3_*"))):
            try:
                same = (md_path.read_text(encoding="utf-8") == enriched_md
                        and json.loads(su_path.read_text()) == su_result
                        and json.loads(meta_path.read_text())["source_hash"] == source_hash)
            except (OSError, ValueError, TypeError, KeyError) as exc:
                raise conflict(folder, "incomplete Stage 1 snapshot") from exc
            if not same:
                raise conflict(folder, "Stage 1 inputs changed")
            return inlined
        if force:
            archive_results(folder, 1)
        emit_inlined_skill(inlined, enriched_md, output_dir, skill_dir)
        su_path.write_text(json.dumps(su_result, indent=2, ensure_ascii=False) + "\n")
    return inlined
