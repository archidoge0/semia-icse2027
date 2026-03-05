"""Stage 1: Inline — skill directory → single Markdown (InlinedSkill).

Fully deterministic.  Merges references at link points, inlines code at
first mention, appends unreferenced files.  No heuristics, no LLM.
"""

from __future__ import annotations

from pathlib import Path

from .append_unreferenced import append_unreferenced
from .code_inline import inline_code_files
from .emit import build_inlined_skill, compute_source_hash, emit_inlined_skill
from .file_inventory import build_file_inventory
from .front_matter import parse_front_matter
from .reference_merge import merge_references
from .types import AttributedLine, InlinedSkill, alines_to_enriched

SKILLS_ROOT = Path("resources/skills/skills")


def run_stage1(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> InlinedSkill:
    """Run all Stage 1 passes for a single skill and write the result."""
    skill_dir = SKILLS_ROOT / skill_id
    if not skill_dir.is_dir():
        raise FileNotFoundError(f"Skill directory not found: {skill_dir}")

    # Pass 1.1 — file inventory
    inventory = build_file_inventory(skill_dir)

    # Locate SKILL.md
    skill_md_path = skill_dir / "SKILL.md"
    if not skill_md_path.exists():
        skill_md_path = skill_dir / "skill.md"
    if not skill_md_path.exists():
        raise FileNotFoundError(f"No SKILL.md in {skill_dir}")

    skill_md = skill_md_path.read_text(encoding="utf-8", errors="replace")

    # Mark SKILL.md as consumed
    for fe in inventory:
        if fe.path == skill_md_path.name:
            fe.disposition = "inlined_at_reference"

    # Pass 1.2 — front matter
    front_matter, _fm_lines = parse_front_matter(skill_md)

    # Seed attributed lines from SKILL.md
    alines: list[AttributedLine] = [
        AttributedLine(line, "SKILL.md", i + 1)
        for i, line in enumerate(skill_md.splitlines())
    ]

    # Pass 1.3 — merge references
    alines = merge_references(alines, skill_dir, inventory)

    # Pass 1.4 — inline code files
    alines = inline_code_files(alines, skill_dir, inventory)

    # Pass 1.5 — append unreferenced
    alines = append_unreferenced(alines, skill_dir, inventory)

    # Build enriched_md + source_map
    enriched_md, source_map = alines_to_enriched(alines)

    # Pass 1.6 — compute hash, assemble, write
    source_hash = compute_source_hash(skill_dir, inventory)

    inlined = build_inlined_skill(
        skill_id=skill_id,
        front_matter=front_matter,
        enriched_md=enriched_md,
        source_map=source_map,
        source_hash=source_hash,
        file_inventory=inventory,
    )

    emit_inlined_skill(inlined, output_dir)
    return inlined
