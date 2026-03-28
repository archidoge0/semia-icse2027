"""Stage 3: Canonical Contract Synthesis.

Reads a Stage 2 rough contract and synthesizes a canonical DSL contract
via LLM with compile + DSL-checker validation in the loop.
"""

from __future__ import annotations

from pathlib import Path

from .synthesize import SynthesisError, synthesize_canonical


def run_stage3(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Run Stage 3 for a single skill: synthesize canonical contract."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    skill_dir = output_dir / stem

    rough_path = skill_dir / "stage2_rough_contract.py"
    if not rough_path.exists():
        raise FileNotFoundError(
            f"Stage 2 artifact not found: {rough_path}\n"
            "Run Stage 2 first or provide a rough contract manually."
        )

    rough_source = rough_path.read_text(encoding="utf-8")

    n_candidates = 0

    def _save_candidate(iteration: int, source: str) -> None:
        nonlocal n_candidates
        path = skill_dir / f"stage3_canonical_contract_{iteration}.py"
        path.write_text(source, encoding="utf-8")
        n_candidates += 1

    canonical_source = synthesize_canonical(
        rough_source,
        on_candidate=_save_candidate,
        verbose=verbose,
    )

    out_path = skill_dir / "stage3_canonical_contract.py"
    out_path.write_text(canonical_source, encoding="utf-8")
    if verbose:
        print(f"    Wrote {n_candidates} candidate(s) + {out_path}")
