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

    n_iterations = int(os.environ.get("SEMIA_AUDIT_STAGE2_N_ITERATIONS", "10"))
    max_retries = int(os.environ.get("SEMIA_AUDIT_STAGE2_MAX_RETRIES", "5"))
    granularity_w = float(os.environ.get("SEMIA_AUDIT_STAGE2_GRANULARITY_WEIGHT", "0.02"))
    plateau_min = float(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT", "0.01"))
    plateau_pat = int(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE", "3"))
    resume_from_str = os.environ.get("SEMIA_AUDIT_STAGE2_RESUME_FROM")

    start_from: str | None = None
    start_iteration: int = 0
    resume_source_iter: int | None = None
    prior_chain: list[int] | None = None
    prior_iterations: list[dict] = []

    if resume_from_str is not None:
        # Explicit resume: use the specified iteration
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
    else:
        # Auto-resume: detect from existing metadata
        resume_state = _auto_resume(skill_dir, n_iterations, plateau_pat, plateau_min, verbose)
        if resume_state is not None:
            if resume_state["skip"]:
                if verbose:
                    print(
                        f"    Stage 2: skipping (previous run plateau-stopped "
                        f"at iter {resume_state['selected']}, "
                        f"score={resume_state['score']:.4f})"
                    )
                return
            start_from = resume_state["source"]
            start_iteration = resume_state["start_iteration"]
            resume_source_iter = resume_state["resume_source_iter"]
            prior_chain = resume_state["prior_chain"]
            prior_iterations = resume_state["prior_iterations"]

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
        granularity_weight=granularity_w,
        plateau_min_improvement=plateau_min,
        plateau_patience=plateau_pat,
        start_from=start_from,
        start_iteration=start_iteration,
        resume_source_iter=resume_source_iter,
        prior_chain=prior_chain,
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
        "granularity_weight": granularity_w,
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


def _auto_resume(
    skill_dir: Path,
    n_iterations: int,
    plateau_patience: int,
    plateau_min_improvement: float,
    verbose: bool,
) -> dict | None:
    """Detect whether a previous run exists and decide: skip or resume.

    Returns ``None`` if no previous run exists.
    Returns ``{"skip": True, ...}`` if the previous run plateau-stopped.
    Returns ``{"skip": False, "source": ..., "start_iteration": ..., ...}``
    if the previous run did not plateau-stop and can be continued.
    """
    meta_path = skill_dir / "stage2_metadata.json"
    if not meta_path.exists():
        return None

    existing = json.loads(meta_path.read_text(encoding="utf-8"))
    iterations = existing.get("iterations", [])
    chain = existing.get("chain", [])
    selected = existing.get("selected_iteration")

    if not iterations or selected is None:
        return None

    # Detect whether the previous run plateau-stopped:
    # check if the last N accepted iterations had improvement < threshold
    accepted_scores: list[float] = []
    for idx in chain:
        rec = next((r for r in iterations if r.get("iteration") == idx), None)
        if rec and rec.get("score") is not None:
            accepted_scores.append(rec["score"])

    was_plateau = False
    if len(accepted_scores) >= plateau_patience + 1:
        recent = accepted_scores[-(plateau_patience + 1):]
        improvements = [recent[i+1] - recent[i] for i in range(len(recent) - 1)]
        was_plateau = all(imp < plateau_min_improvement for imp in improvements)

    # Also check: if all n_iterations were used and no room to continue
    max_iter_used = max(r.get("iteration", 0) for r in iterations)

    final_score = accepted_scores[-1] if accepted_scores else 0.0

    if was_plateau:
        return {
            "skip": True,
            "selected": selected,
            "score": final_score,
        }

    # Not plateau-stopped: resume from the latest accepted iteration
    candidate_path = skill_dir / f"stage2_rough_contract_{selected}.py"
    if not candidate_path.exists():
        return None

    source = candidate_path.read_text(encoding="utf-8")
    start_iteration = max_iter_used + 1

    prior_iterations = [
        rec for rec in iterations
        if rec.get("iteration", -1) < start_iteration
    ]

    if verbose:
        print(
            f"    Stage 2: auto-resuming from iter {selected} "
            f"(score={final_score:.4f}), "
            f"continuing at iter {start_iteration}"
        )

    return {
        "skip": False,
        "source": source,
        "start_iteration": start_iteration,
        "resume_source_iter": selected,
        "prior_chain": chain,
        "prior_iterations": prior_iterations,
    }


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
