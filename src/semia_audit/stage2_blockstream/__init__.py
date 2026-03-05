"""Stage 2: DocAST → BlockStream.

Fully deterministic (analogous to lexing + AST construction).  Parses the
inlined Markdown from Stage 1 into a marko AST, then linearizes it into an
arena of blocks plus their preorder traversal.
"""

from __future__ import annotations

import json
from pathlib import Path

from ..stage1_inline.types import InlinedSkill
from ..types import BlockStream
from .linearize import linearize
from .parse import parse_markdown


def run_stage2(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> BlockStream:
    """Run all Stage 2 passes for a single skill and write the result."""
    owner, slug = skill_id.split("/", 1)
    stage1_path = Path("output/stage1") / f"{owner}__{slug}.json"
    if not stage1_path.exists():
        raise FileNotFoundError(
            f"Stage 1 output not found: {stage1_path}  (run stage 1 first)"
        )

    inlined = InlinedSkill.model_validate_json(stage1_path.read_text(encoding="utf-8"))

    # Pass 2.1 — parse
    pr = parse_markdown(inlined.enriched_md)

    # Pass 2.2 — linearize
    bs = linearize(
        doc=pr.doc,
        full_lines=pr.full_lines,
        source_map=inlined.source_map,
        fm_line_count=pr.fm_line_count,
        stripped_text=pr.stripped_text,
    )

    # Write output
    out_path = output_dir / f"{owner}__{slug}.json"
    out_path.write_text(
        json.dumps(bs.model_dump(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return bs
