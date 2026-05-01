"""Stage 2: SDL Fact Synthesis.

Reads a Stage 1 inlined skill markdown and synthesizes Souffle SDL facts
via reviewer-chain LLM synthesis with structural validation and scoring.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from .synthesize import SynthesisError, synthesize_facts


def _write_stage2_metadata(
    meta_path: Path,
    *,
    skill_id: str,
    n_iterations: int,
    max_retries: int,
    plateau_min_improvement: float,
    plateau_patience: int,
    selected_iteration: int | None,
    chain: list[int],
    iterations: list[dict],
    completed: bool,
    stop_reason: str | None,
) -> None:
    iter0 = next((r for r in iterations if r.get("iteration") == 0), None)
    first_attempt_valid: bool | None
    if iter0 is None:
        first_attempt_valid = None
    else:
        first_attempt_valid = bool(iter0.get("valid")) and iter0.get("attempts", 1) == 1

    metadata = {
        "skill_id": skill_id,
        "mode": "reviewer",
        "n_iterations": n_iterations,
        "max_retries": max_retries,
        "plateau_min_improvement": plateau_min_improvement,
        "plateau_patience": plateau_patience,
        "selected_iteration": selected_iteration,
        "first_attempt_valid": first_attempt_valid,
        "chain": chain,
        "iterations": iterations,
        "completed": completed,
        "stop_reason": stop_reason,
    }
    meta_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")


def run_stage2(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Run Stage 2 for a single skill: synthesize SDL facts."""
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

    max_doc_bytes = int(os.environ.get("SEMIA_AUDIT_STAGE2_MAX_DOC_BYTES", str(2 * 1024 * 1024)))
    if len(skill_document.encode("utf-8")) > max_doc_bytes:
        raise ValueError(
            f"Stage 2: skill document too large "
            f"({len(skill_document.encode('utf-8')) / 1024 / 1024:.1f} MB > "
            f"{max_doc_bytes / 1024 / 1024:.1f} MB limit). "
            f"Set SEMIA_AUDIT_STAGE2_MAX_DOC_BYTES to override."
        )

    semantic_units = _load_semantic_units(skill_dir)

    n_iterations = int(os.environ.get("SEMIA_AUDIT_STAGE2_N_ITERATIONS", "5"))
    max_retries = int(os.environ.get("SEMIA_AUDIT_STAGE2_MAX_RETRIES", "3"))
    plateau_min = float(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_MIN_IMPROVEMENT", "0.01"))
    plateau_pat = int(os.environ.get("SEMIA_AUDIT_STAGE2_PLATEAU_PATIENCE", "3"))
    resume_from_str = os.environ.get("SEMIA_AUDIT_STAGE2_RESUME_FROM")

    start_from: str | None = None
    start_iteration: int = 0
    resume_source_iter: int | None = None
    prior_chain: list[int] | None = None
    prior_iterations: list[dict] = []

    if resume_from_str is not None:
        resume_iter = int(resume_from_str)
        candidate_path = skill_dir / f"stage2_skill_facts_{resume_iter}.dl"
        if not candidate_path.exists():
            raise FileNotFoundError(
                f"Cannot resume: {candidate_path} not found"
            )
        start_from = candidate_path.read_text(encoding="utf-8")
        start_iteration = resume_iter + 1
        resume_source_iter = resume_iter

        meta_path = skill_dir / "stage2_metadata.json"
        if meta_path.exists():
            existing = json.loads(meta_path.read_text(encoding="utf-8"))
            prior_iterations = [
                rec for rec in existing.get("iterations", [])
                if rec.get("iteration", -1) < start_iteration
            ]
            prior_chain = [
                idx for idx in existing.get("chain", [])
                if isinstance(idx, int) and idx <= resume_iter
            ]
    else:
        resume_state = _auto_resume(skill_dir, n_iterations, plateau_pat, plateau_min, verbose)
        if resume_state is not None:
            if resume_state["skip"]:
                if verbose:
                    reason = resume_state["reason"]
                    if reason == "plateau":
                        print(
                            f"    Stage 2: skipping (previous run plateau-stopped "
                            f"at iter {resume_state['selected']}, "
                            f"score={resume_state['score']:.4f})"
                        )
                    elif reason == "ceiling":
                        print(
                            f"    Stage 2: skipping (previous run ceiling-stopped "
                            f"at iter {resume_state['selected']}, "
                            f"score={resume_state['score']:.4f})"
                        )
                    else:
                        print(
                            f"    Stage 2: skipping (previous run exhausted "
                            f"iteration budget at iter {resume_state['selected']}, "
                            f"score={resume_state['score']:.4f})"
                        )
                return
            start_from = resume_state["source"]
            start_iteration = resume_state["start_iteration"]
            resume_source_iter = resume_state["resume_source_iter"]
            prior_chain = resume_state["prior_chain"]
            prior_iterations = resume_state["prior_iterations"]

    n_candidates = 0
    progress_iterations = list(prior_iterations)
    meta_path = skill_dir / "stage2_metadata.json"

    def _write_metadata(
        selected_iteration: int | None,
        chain: list[int],
        iterations: list[dict],
        *,
        completed: bool,
        stop_reason: str | None,
    ) -> None:
        _write_stage2_metadata(
            meta_path,
            skill_id=skill_id,
            n_iterations=n_iterations,
            max_retries=max_retries,
            plateau_min_improvement=plateau_min,
            plateau_patience=plateau_pat,
            selected_iteration=selected_iteration,
            chain=chain,
            iterations=iterations,
            completed=completed,
            stop_reason=stop_reason,
        )

    def _save_candidate(iteration: int, source: str, record: dict) -> None:
        nonlocal n_candidates
        path = skill_dir / f"stage2_skill_facts_{iteration}.dl"
        path.write_text(source, encoding="utf-8")
        n_candidates += 1

    def _save_progress(
        record: dict,
        selected_iteration: int | None,
        chain: list[int],
        completed: bool,
        stop_reason: str | None,
    ) -> None:
        progress_iterations.append(record)
        _write_metadata(
            selected_iteration,
            chain,
            progress_iterations,
            completed=completed,
            stop_reason=stop_reason,
        )

    result = synthesize_facts(
        skill_document,
        semantic_units=semantic_units,
        n_iterations=n_iterations,
        max_retries=max_retries,
        plateau_min_improvement=plateau_min,
        plateau_patience=plateau_pat,
        start_from=start_from,
        start_iteration=start_iteration,
        resume_source_iter=resume_source_iter,
        prior_chain=prior_chain,
        on_candidate=_save_candidate,
        on_iteration=_save_progress,
        verbose=verbose,
    )

    out_path = skill_dir / "stage2_skill_facts.dl"
    out_path.write_text(result.source, encoding="utf-8")
    if verbose:
        print(f"    Wrote {n_candidates} candidate(s) + {out_path}")

    _write_metadata(
        result.selected_iteration,
        result.chain,
        progress_iterations,
        completed=True,
        stop_reason=result.stop_reason,
    )
    if verbose:
        print(f"    Wrote {meta_path}")


def _auto_resume(
    skill_dir: Path,
    n_iterations: int,
    plateau_patience: int,
    plateau_min_improvement: float,
    verbose: bool,
) -> dict | None:
    """Detect whether a previous run exists and decide: skip or resume."""
    meta_path = skill_dir / "stage2_metadata.json"
    if not meta_path.exists():
        return None

    existing = json.loads(meta_path.read_text(encoding="utf-8"))
    iterations = existing.get("iterations", [])
    chain = existing.get("chain", [])
    selected = existing.get("selected_iteration")
    completed = existing.get("completed")
    stop_reason = existing.get("stop_reason")

    if not iterations or selected is None:
        return None

    if completed is None:
        # Legacy metadata was only written after a successful Stage 2 finish.
        completed = True

    accepted_scores: list[float] = []
    for idx in chain:
        rec = next((r for r in iterations if r.get("iteration") == idx), None)
        if rec and rec.get("score") is not None:
            accepted_scores.append(rec["score"])

    was_plateau = False
    if stop_reason is None and len(accepted_scores) >= plateau_patience + 1:
        recent = accepted_scores[-(plateau_patience + 1):]
        improvements = [recent[i+1] - recent[i] for i in range(len(recent) - 1)]
        was_plateau = all(imp < plateau_min_improvement for imp in improvements)

    max_iter_used = max(r.get("iteration", 0) for r in iterations)
    final_score = accepted_scores[-1] if accepted_scores else 0.0
    inferred_stop_reason = stop_reason

    if stop_reason == "plateau" or (stop_reason is None and completed and was_plateau):
        inferred_stop_reason = "plateau"
        if existing.get("completed") is None or existing.get("stop_reason") != inferred_stop_reason:
            _write_stage2_metadata(
                meta_path,
                skill_id=existing.get("skill_id", ""),
                n_iterations=existing.get("n_iterations", n_iterations),
                max_retries=existing.get("max_retries", 5),
                plateau_min_improvement=existing.get("plateau_min_improvement", plateau_min_improvement),
                plateau_patience=existing.get("plateau_patience", plateau_patience),
                selected_iteration=selected,
                chain=chain,
                iterations=iterations,
                completed=completed,
                stop_reason=inferred_stop_reason,
            )
        return {
            "skip": True,
            "reason": "plateau",
            "selected": selected,
            "score": final_score,
        }

    if stop_reason == "ceiling" and completed:
        return {
            "skip": True,
            "reason": "ceiling",
            "selected": selected,
            "score": final_score,
        }

    if max_iter_used + 1 >= n_iterations:
        inferred_stop_reason = "exhausted"
        if existing.get("completed") is None or existing.get("stop_reason") != inferred_stop_reason:
            _write_stage2_metadata(
                meta_path,
                skill_id=existing.get("skill_id", ""),
                n_iterations=existing.get("n_iterations", n_iterations),
                max_retries=existing.get("max_retries", 5),
                plateau_min_improvement=existing.get("plateau_min_improvement", plateau_min_improvement),
                plateau_patience=existing.get("plateau_patience", plateau_patience),
                selected_iteration=selected,
                chain=chain,
                iterations=iterations,
                completed=completed,
                stop_reason=inferred_stop_reason,
            )
        return {
            "skip": True,
            "reason": "exhausted",
            "selected": selected,
            "score": final_score,
        }

    candidate_path = skill_dir / f"stage2_skill_facts_{selected}.dl"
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
