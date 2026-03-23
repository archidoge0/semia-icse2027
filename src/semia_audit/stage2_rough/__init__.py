"""Stage 2: Rough Contract Synthesis.

Reads a Stage 1 inlined skill markdown and synthesizes a rough contract
via reviewer-chain LLM synthesis with structural validation and scoring.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .synthesize import SynthesisError, synthesize_rough


def run_stage2(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Run Stage 2 for a single skill: synthesize rough contract."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    skill_dir = output_dir / stem

    inlined_path = skill_dir / "stage1_SKILLS_INLINED.md"
    if not inlined_path.exists():
        raise FileNotFoundError(
            f"Stage 1 artifact not found: {inlined_path}\n"
            "Run Stage 1 first."
        )

    skill_document = inlined_path.read_text(encoding="utf-8")

    semantic_units = _load_semantic_units(skill_dir)
    permitted_imports = _load_permitted_imports(skill_dir)

    n_iterations = int(os.environ.get("SEMIA_AUDIT_STAGE2_N_ITERATIONS", "4"))
    max_retries = int(os.environ.get("SEMIA_AUDIT_STAGE2_MAX_RETRIES", "3"))
    plateau_min = float(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT", "0.01"))
    plateau_pat = int(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE", "1"))
    resume_from_str = os.environ.get("SEMIA_AUDIT_STAGE2_RESUME_FROM")

    start_from: str | None = None
    start_iteration: int = 0
    prior_iterations: list[dict] = []

    if resume_from_str is not None:
        resume_iter = int(resume_from_str)
        candidate_path = skill_dir / f"stage2_rough_contract_{resume_iter}.py"
        if not candidate_path.exists():
            raise FileNotFoundError(
                f"Cannot resume: {candidate_path} not found"
            )
        start_from = candidate_path.read_text(encoding="utf-8")
        start_iteration = resume_iter + 1

        meta_path = skill_dir / "stage2_metadata.json"
        if meta_path.exists():
            existing = json.loads(meta_path.read_text(encoding="utf-8"))
            prior_iterations = [
                rec for rec in existing.get("iterations", [])
                if rec.get("iteration", -1) < start_iteration
            ]

    n_candidates = 0

    def _save_candidate(iteration: int, source: str, record: dict) -> None:
        nonlocal n_candidates
        path = skill_dir / f"stage2_rough_contract_{iteration}.py"
        path.write_text(source, encoding="utf-8")
        n_candidates += 1

    result = synthesize_rough(
        skill_document,
        semantic_units=semantic_units,
        permitted_imports=permitted_imports,
        n_iterations=n_iterations,
        max_retries=max_retries,
        plateau_min_improvement=plateau_min,
        plateau_patience=plateau_pat,
        start_from=start_from,
        start_iteration=start_iteration,
        on_candidate=_save_candidate,
        verbose=verbose,
    )

    out_path = skill_dir / "stage2_rough_contract.py"
    out_path.write_text(result.source, encoding="utf-8")
    if verbose:
        print(f"    Wrote {n_candidates} candidate(s) + {out_path}")

    all_iterations = prior_iterations + result.iterations

    metadata = {
        "skill_id": skill_id,
        "mode": "reviewer",
        "n_iterations": n_iterations,
        "max_retries": max_retries,
        "plateau_min_improvement": plateau_min,
        "plateau_patience": plateau_pat,
        "selected_iteration": result.selected_iteration,
        "chain": result.chain,
        "iterations": all_iterations,
    }
    meta_path = skill_dir / "stage2_metadata.json"
    meta_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    if verbose:
        print(f"    Wrote {meta_path}")


def _load_semantic_units(skill_dir: Path) -> list[dict]:
    path = skill_dir / "stage1_semantic_units.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("units", [])


def _load_permitted_imports(skill_dir: Path) -> frozenset[str]:
    path = skill_dir / "stage1_metadata.json"
    if not path.exists():
        return frozenset()
    data = json.loads(path.read_text(encoding="utf-8"))
    inventory = data.get("file_inventory", [])
    names: set[str] = set()
    for entry in inventory:
        p = entry.get("path", "")
        if entry.get("disposition") == "copied" and (
            p.endswith(".py") or p.endswith(".js")
        ):
            stem = p.rsplit("/", 1)[-1].rsplit(".", 1)[0]
            names.add(stem)
    return frozenset(names)
