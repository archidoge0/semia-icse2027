"""Stage 2 synthesis: reviewer chain with structural checker + scorer.

Iteration 0 is a cold-start synthesis.  Iterations 1+ review and refine the
current-best facts.  If a review iteration scores lower than the current
best, the iteration is rejected (rollback) and the next iteration branches
from the current best again (Markov property).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from .. import llm
from .checker import check as run_checker
from .extract import extract_dl_source
from .prompts import (
    RETRY_PROMPT_TEMPLATE,
    REVIEW_PROMPT_TEMPLATE,
    USER_PROMPT_TEMPLATE,
    build_system_prompt,
)
from .patch import apply_incremental, parse_incremental_diff
from .scorer import ScoreResult, score as run_scorer


class SynthesisError(Exception):
    """Raised when synthesis fails after all iterations are exhausted."""


@dataclass
class SynthesisResult:
    """Holds the winning source and per-iteration metadata."""

    source: str
    selected_iteration: int
    stop_reason: str = "exhausted"
    chain: list[int] = field(default_factory=list)
    iterations: list[dict[str, Any]] = field(default_factory=list)


PLATEAU_MIN_IMPROVEMENT = 0.01
PLATEAU_PATIENCE = 3


def synthesize_facts(
    skill_document: str,
    *,
    semantic_units: list[dict[str, Any]] | None = None,
    n_iterations: int = 10,
    max_retries: int = 5,
    plateau_min_improvement: float = PLATEAU_MIN_IMPROVEMENT,
    plateau_patience: int = PLATEAU_PATIENCE,
    start_from: str | None = None,
    start_iteration: int = 0,
    resume_source_iter: int | None = None,
    prior_chain: list[int] | None = None,
    on_candidate: Callable[[int, str, dict[str, Any]], None] | None = None,
    on_iteration: Callable[[dict[str, Any], int | None, list[int], bool, str | None], None] | None = None,
    verbose: bool = False,
) -> SynthesisResult:
    """Reviewer-chain SDL fact synthesis.

    Iteration 0 (or the first iteration when *start_from* is ``None``) is a
    cold-start synthesis.  Subsequent iterations review and refine the
    current-best facts.  If a reviewed candidate scores lower than the
    current best, the iteration is rejected and the next one branches from
    the current best again.

    *start_from* allows resuming from a previously saved candidate.
    *start_iteration* sets the iteration counter origin for resume runs.
    *on_candidate* is called immediately after each valid candidate is scored
    so the caller can persist results incrementally.
    *on_iteration* is called after each iteration record is finalized so the
    caller can checkpoint metadata incrementally.
    """
    system_prompt = build_system_prompt()
    units = semantic_units or []

    current_source: str | None = start_from
    current_score: ScoreResult | None = None
    current_iter: int | None = None

    if current_source is not None:
        current_score = run_scorer(current_source, units)
        current_iter = (
            resume_source_iter
            if resume_source_iter is not None
            else start_iteration - 1
        )

    chain: list[int] = list(prior_chain) if prior_chain else []
    if current_iter is not None and current_iter not in chain:
        chain.append(current_iter)

    iteration_records: list[dict[str, Any]] = []
    plateau_counter = 0
    stop_reason = "exhausted"
    prev_accepted_score: float | None = (
        current_score.composite if current_score is not None else None
    )

    if verbose:
        print(
            f"    Stage 2: {n_iterations - start_iteration} iteration(s) "
            f"[{start_iteration}..{n_iterations - 1}], "
            f"max_retries={max_retries}, "
            f"semantic_units={len(units)}, "
            f"plateau_stop={plateau_min_improvement}×{plateau_patience}"
        )
        if current_score is not None:
            print(
                f"    Stage 2: resuming from iteration {current_iter} "
                f"(score={current_score.composite:.4f})"
            )

    for iteration in range(start_iteration, n_iterations):
        is_last_iteration = iteration == n_iterations - 1
        new_source, attempts = _run_iteration(
            system_prompt=system_prompt,
            skill_document=skill_document,
            current_facts=current_source,
            current_score=current_score,
            max_retries=max_retries,
            iteration=iteration,
            verbose=verbose,
        )

        if new_source is None:
            iteration_records.append({
                "iteration": iteration,
                "valid": False,
                "attempts": attempts,
                "parent": current_iter,
            })
            if on_iteration is not None:
                on_iteration(
                    iteration_records[-1],
                    current_iter,
                    list(chain),
                    is_last_iteration and current_source is not None,
                    "exhausted" if is_last_iteration and current_source is not None else None,
                )
            continue

        new_sc = run_scorer(new_source, units)

        effective_score = new_sc.composite
        baseline = current_score.composite if current_score is not None else None
        accepted = baseline is None or effective_score >= baseline

        record: dict[str, Any] = {
            "iteration": iteration,
            "valid": True,
            "attempts": attempts,
            "accepted": accepted,
            "parent": current_iter,
            "score": round(new_sc.composite, 6),
            "effective_score": round(effective_score, 6),
            "semantic_coverage": round(new_sc.semantic_coverage, 6),
            "dataflow_coherence": round(new_sc.dataflow_coherence, 6),
            "completeness": round(new_sc.completeness, 6),
            "density": round(new_sc.density, 6),
            "matched_units": new_sc.matched_units,
            "total_units": new_sc.total_units,
            "action_count": new_sc.action_count,
            "call_count": new_sc.call_count,
            "total_facts": new_sc.total_facts,
        }

        iteration_records.append(record)

        status = "accepted" if accepted else "rejected (rollback)"
        if verbose:
            print(
                f"    Stage 2 [iter {iteration}]: score={new_sc.composite:.4f} "
                f"(cov={new_sc.semantic_coverage:.3f} "
                f"df={new_sc.dataflow_coherence:.3f} "
                f"comp={new_sc.completeness:.3f} "
                f"dens={new_sc.density:.3f}) — {status}"
            )

        plateau_reached = False
        score_ceiling = False
        if accepted:
            if new_sc.composite >= 0.97:
                score_ceiling = True
                stop_reason = "ceiling"
                if verbose:
                    print(
                        f"    Stage 2: ceiling stop at iteration {iteration} "
                        f"(composite={new_sc.composite:.4f} >= 0.97)"
                    )
            else:
                improvement = (
                    new_sc.composite - prev_accepted_score
                    if prev_accepted_score is not None
                    else new_sc.composite
                )
                if improvement < plateau_min_improvement:
                    plateau_counter += 1
                else:
                    plateau_counter = 0
                prev_accepted_score = new_sc.composite

            current_source = new_source
            current_score = new_sc
            current_iter = iteration
            chain.append(iteration)

            if plateau_counter >= plateau_patience:
                plateau_reached = True
                stop_reason = "plateau"
                if verbose:
                    print(
                        f"    Stage 2: plateau stop at iteration {iteration} "
                        f"({plateau_counter} consecutive accepted iterations "
                        f"with improvement < {plateau_min_improvement})"
                    )

        if on_candidate is not None:
            on_candidate(iteration, new_source, record)

        if on_iteration is not None:
            on_iteration(
                record,
                current_iter,
                list(chain),
                plateau_reached or score_ceiling or (is_last_iteration and current_source is not None),
                "plateau"
                if plateau_reached
                else ("ceiling" if score_ceiling
                else ("exhausted" if is_last_iteration and current_source is not None else None)),
            )

        if plateau_reached or score_ceiling:
            break

    if current_source is None:
        raise SynthesisError(
            f"Stage 2 synthesis: no valid candidate after "
            f"{n_iterations - start_iteration} iteration(s)"
        )

    assert current_iter is not None
    if verbose:
        print(
            f"    Stage 2: selected iteration {current_iter} "
            f"(score={current_score.composite:.4f})"  # type: ignore[union-attr]
        )

    return SynthesisResult(
        source=current_source,
        selected_iteration=current_iter,
        stop_reason=stop_reason,
        chain=chain,
        iterations=iteration_records,
    )


def _format_score_feedback(sc: ScoreResult) -> str:
    """Format scorer results as structured feedback for the LLM."""
    lines = [
        f"- semantic_coverage:  {sc.semantic_coverage:.3f}  "
        f"({sc.matched_units}/{sc.total_units} semantic units matched)",
        f"- dataflow_coherence: {sc.dataflow_coherence:.3f}  "
        f"(SSA chain validity)",
        f"- completeness:       {sc.completeness:.3f}  "
        f"(actions with call chains)",
        f"- density:            {sc.density:.3f}  "
        f"(annotation richness)",
        f"- composite:          {sc.composite:.3f}  "
        f"(= coverage × coherence × completeness)",
        f"- structure: {sc.action_count} actions, {sc.call_count} calls, "
        f"{sc.total_facts} total facts",
    ]
    return "\n".join(lines)


def _run_iteration(
    *,
    system_prompt: str,
    skill_document: str,
    current_facts: str | None,
    current_score: ScoreResult | None,
    max_retries: int,
    iteration: int,
    verbose: bool,
) -> tuple[str | None, int]:
    """Run one synthesis iteration with up to *max_retries* retry rounds.

    Returns (source, attempts) where attempts is 1-based count of LLM calls made.
    """
    if current_facts is None:
        user_prompt = USER_PROMPT_TEMPLATE.format(
            skill_document=skill_document,
        )
    else:
        score_feedback = (
            _format_score_feedback(current_score)
            if current_score is not None
            else "No scores available yet."
        )
        user_prompt = REVIEW_PROMPT_TEMPLATE.format(
            skill_document=skill_document,
            current_facts=current_facts,
            score_feedback=score_feedback,
        )

    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    mode = "review" if current_facts else "seed"
    is_incremental = current_facts is not None
    for attempt in range(1 + max_retries):
        label = f"iter {iteration} ({mode})" + (
            "" if attempt == 0 else f" retry {attempt}/{max_retries}"
        )
        if verbose:
            print(f"    Stage 2 [{label}]: calling LLM...")

        response = llm.chat_completion(messages, verbose=verbose)

        # For review iterations (attempt 0 only), try incremental merge
        source: str | None = None
        if is_incremental and attempt == 0:
            dl_block = extract_dl_source(response)
            diff = parse_incremental_diff(dl_block) if dl_block else None
            if diff is not None:
                source = apply_incremental(current_facts, diff)  # type: ignore[arg-type]
                if verbose:
                    n_ops = len(diff.get("add", [])) + len(diff.get("remove", set())) + len(diff.get("replace", {}))
                    print(f"    Stage 2 [{label}]: merged incremental diff ({n_ops} ops, {len(source)}ch)")
            else:
                # LLM output a full rewrite — use it directly as fallback
                source = dl_block
                if verbose:
                    print(f"    Stage 2 [{label}]: full rewrite fallback ({len(source or '')}ch)")

        if source is None:
            source = extract_dl_source(response)
            if verbose:
                print(f"    Stage 2 [{label}]: extracted {len(source)}ch")

        errors = run_checker(source)
        if not errors:
            if verbose:
                print(f"    Stage 2 [{label}]: validation PASSED")
            return source, attempt + 1

        error_text = "\n".join(errors)
        if verbose:
            print(f"    Stage 2 [{label}]: validation FAILED ({len(errors)} error(s))")
            for e in errors[:5]:
                print(f"      | {e}")

        messages.append({"role": "assistant", "content": response})
        messages.append({
            "role": "user",
            "content": RETRY_PROMPT_TEMPLATE.format(error=error_text),
        })

        # Keep only system + original user + last assistant/retry pair to avoid
        # context bloat on repeated retries.
        if len(messages) > 4:
            messages = messages[:2] + messages[-2:]

    if verbose:
        print(f"    Stage 2 [iter {iteration}]: exhausted retries, no valid candidate")
    return None, 1 + max_retries
