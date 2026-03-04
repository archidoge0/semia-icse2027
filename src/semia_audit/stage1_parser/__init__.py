"""Stage 1: Skill directory -> InlinedSkill."""

from __future__ import annotations

import hashlib
import json
import logging
from datetime import datetime, timezone
from pathlib import Path

from ..types import SKILLS_DIR, STAGE1_DIR, skill_id_to_filename
from .enricher import enrich
from .file_inventory import scan_skill_directory
from .front_matter import extract_front_matter
from .types import InlinedSkill

logger = logging.getLogger(__name__)


def _compute_source_hash(skill_dir: Path) -> str:
    h = hashlib.sha256()
    for file_path in sorted(skill_dir.rglob("*")):
        if file_path.is_file():
            try:
                h.update(file_path.read_bytes())
            except OSError:
                pass
    return h.hexdigest()


def process_skill(skill_dir: Path) -> InlinedSkill:
    """Parse a single skill directory into an InlinedSkill."""
    owner = skill_dir.parent.name
    slug = skill_dir.name
    skill_id = f"{owner}/{slug}"

    skill_md_path = skill_dir / "SKILL.md"
    if not skill_md_path.is_file():
        raise FileNotFoundError(f"No SKILL.md found in {skill_dir}")

    raw_text = skill_md_path.read_text(encoding="utf-8", errors="replace")
    front_matter, body = extract_front_matter(raw_text)

    file_inventory = scan_skill_directory(skill_dir)
    source_hash = _compute_source_hash(skill_dir)

    enriched_md, updated_inventory = enrich(skill_dir, body, file_inventory)

    return InlinedSkill(
        skill_id=skill_id,
        front_matter=front_matter,
        enriched_md=enriched_md,
        source_hash=source_hash,
        file_inventory=updated_inventory,
    )


def run_stage1(
    skill_ids: list[str] | None = None,
    skills_dir: Path = SKILLS_DIR,
    output_dir: Path = STAGE1_DIR,
) -> list[str]:
    """Run Stage 1 on all (or selected) skills. Returns list of processed skill_ids."""
    output_dir.mkdir(parents=True, exist_ok=True)
    processed: list[str] = []
    errors: list[dict] = []

    if skill_ids:
        dirs = []
        for sid in skill_ids:
            parts = sid.split("/", 1)
            if len(parts) != 2:
                logger.warning("Invalid skill_id format: %s", sid)
                continue
            d = skills_dir / parts[0] / parts[1]
            if d.is_dir():
                dirs.append(d)
            else:
                logger.warning("Skill directory not found: %s", d)
    else:
        dirs = sorted(
            d
            for owner in sorted(skills_dir.iterdir()) if owner.is_dir()
            for d in sorted(owner.iterdir()) if d.is_dir()
        )

    total = len(dirs)
    for i, skill_dir in enumerate(dirs, 1):
        owner = skill_dir.parent.name
        slug = skill_dir.name
        skill_id = f"{owner}/{slug}"

        try:
            result = process_skill(skill_dir)
            out_path = output_dir / f"{skill_id_to_filename(skill_id)}.json"
            out_path.write_text(
                result.model_dump_json(indent=2),
                encoding="utf-8",
            )
            processed.append(skill_id)
            if i % 500 == 0 or i == total:
                logger.info("Stage 1: %d / %d skills processed", i, total)
        except Exception as exc:
            logger.warning("Stage 1 error for %s: %s", skill_id, exc)
            errors.append({"skill_id": skill_id, "error": str(exc)})

    manifest = {
        "stage": 1,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "total_skills": total,
        "processed": len(processed),
        "errors": len(errors),
        "error_details": errors[:50],
    }
    (output_dir / "_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )

    logger.info(
        "Stage 1 complete: %d processed, %d errors", len(processed), len(errors)
    )
    return processed
