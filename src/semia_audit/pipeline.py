"""End-to-end pipeline orchestrator."""

from __future__ import annotations

import logging
from pathlib import Path

from .types import SKILLS_DIR, STAGE1_DIR, STAGE2_DIR, STAGE3_DIR, STAGE4_DIR

logger = logging.getLogger(__name__)


def run_pipeline(
    stages: list[int] | None = None,
    skill_ids: list[str] | None = None,
    skills_dir: Path = SKILLS_DIR,
) -> None:
    """Run selected pipeline stages sequentially.

    If *stages* is None, runs all four stages.
    """
    if stages is None:
        stages = [1, 2, 3, 4]

    for stage in sorted(stages):
        if stage == 1:
            logger.info("=== Stage 1: Inlined Skill Parser ===")
            from .stage1_parser import run_stage1
            run_stage1(skill_ids=skill_ids, skills_dir=skills_dir)

        elif stage == 2:
            logger.info("=== Stage 2: IR Extractor ===")
            if not STAGE1_DIR.exists():
                raise FileNotFoundError(
                    f"Stage 1 output not found at {STAGE1_DIR}. "
                    "Run stage 1 first: semia-audit run --stage 1"
                )
            from .stage2_ir import run_stage2
            run_stage2(skill_ids=skill_ids)

        elif stage == 3:
            logger.info("=== Stage 3: ICFG + DFG Builder ===")
            if not STAGE2_DIR.exists():
                raise FileNotFoundError(
                    f"Stage 2 output not found at {STAGE2_DIR}. "
                    "Run stage 2 first: semia-audit run --stage 2"
                )
            from .stage3_graph import run_stage3
            run_stage3(skill_ids=skill_ids)

        elif stage == 4:
            logger.info("=== Stage 4: Analyzer ===")
            if not STAGE3_DIR.exists():
                raise FileNotFoundError(
                    f"Stage 3 output not found at {STAGE3_DIR}. "
                    "Run stage 3 first: semia-audit run --stage 3"
                )
            from .stage4_analyzer import run_stage4
            run_stage4(skill_ids=skill_ids)

        else:
            logger.warning("Unknown stage: %d", stage)
