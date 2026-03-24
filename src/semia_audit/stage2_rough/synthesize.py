"""Stage 2 synthesis: reviewer chain with structural checker + scorer.

Iteration 0 is a cold-start synthesis.  Iterations 1+ review and refine the
current-best contract.  If a review iteration scores lower than the current
best, the iteration is rejected (rollback) and the next iteration branches
from the current best again (Markov property).
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from .. import llm
from .checker import check as run_checker
from .extract import extract_python_source
from .prompts import (
    RETRY_PROMPT_TEMPLATE,
    REVIEW_PROMPT_TEMPLATE,
    USER_PROMPT_TEMPLATE,
    build_system_prompt,
)
from .scorer import (
    DiffResult,
    ScoreResult,
    score as run_scorer,
    structural_diff,
)


class SynthesisError(Exception):
    """Raised when synthesis fails after all iterations are exhausted."""


@dataclass
class SynthesisResult:
    """Holds the winning source and per-iteration metadata."""

    source: str
    selected_iteration: int
    chain: list[int] = field(default_factory=list)
    iterations: list[dict[str, Any]] = field(default_factory=list)


GRANULARITY_WEIGHT = 0.02
PLATEAU_MIN_IMPROVEMENT = 0.01
PLATEAU_PATIENCE = 3


def synthesize_rough(
    skill_document: str,
    *,
    semantic_units: list[dict[str, Any]] | None = None,
    permitted_imports: frozenset[str] = frozenset(),
    n_iterations: int = 10,
    max_retries: int = 5,
    granularity_weight: float = GRANULARITY_WEIGHT,
    plateau_min_improvement: float = PLATEAU_MIN_IMPROVEMENT,
    plateau_patience: int = PLATEAU_PATIENCE,
    start_from: str | None = None,
    start_iteration: int = 0,
    resume_source_iter: int | None = None,
    prior_chain: list[int] | None = None,
    on_candidate: Callable[[int, str, dict[str, Any]], None] | None = None,
    verbose: bool = False,
) -> SynthesisResult:
    """Reviewer-chain rough contract synthesis.

    Iteration 0 (or the first iteration when *start_from* is ``None``) is a
    cold-start synthesis.  Subsequent iterations review and refine the
    current-best contract.  If a reviewed candidate scores lower than the
    current best, the iteration is rejected and the next one branches from
    the current best again.

    *start_from* allows resuming from a previously saved candidate.
    *start_iteration* sets the iteration counter origin for resume runs.
    *on_candidate* is called immediately after each valid candidate is scored
    so the caller can persist results incrementally.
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
        new_source = _run_iteration(
            system_prompt=system_prompt,
            skill_document=skill_document,
            current_contract=current_source,
            permitted_imports=permitted_imports,
            max_retries=max_retries,
            iteration=iteration,
            verbose=verbose,
        )

        if new_source is None:
            iteration_records.append({
                "iteration": iteration,
                "valid": False,
                "parent": current_iter,
            })
            continue

        new_sc = run_scorer(new_source, units)

        diff_data: dict[str, Any] | None = None
        granularity_bonus = 0.0
        if current_source is not None:
            diff = structural_diff(current_source, new_source)
            diff_data = _diff_to_dict(diff)
            old_count = sum(v["old"] for v in diff.counts.values())
            if old_count > 0:
                net_growth = sum(v["new"] for v in diff.counts.values()) - old_count
                granularity_bonus = granularity_weight * max(0, net_growth / old_count)

        effective_score = new_sc.composite + granularity_bonus
        baseline = current_score.composite if current_score is not None else None
        accepted = baseline is None or effective_score >= baseline

        record: dict[str, Any] = {
            "iteration": iteration,
            "valid": True,
            "accepted": accepted,
            "parent": current_iter,
            "score": round(new_sc.composite, 6),
            "granularity_bonus": round(granularity_bonus, 6),
            "effective_score": round(effective_score, 6),
            "semantic_coverage": round(new_sc.semantic_coverage, 6),
            "non_redundancy": round(new_sc.non_redundancy, 6),
            "element_utilization": round(new_sc.element_utilization, 6),
            "matched_units": new_sc.matched_units,
            "total_units": new_sc.total_units,
            "action_count": new_sc.action_count,
            "total_elements": new_sc.total_elements,
        }
        if diff_data is not None:
            record["structural_diff"] = diff_data

        iteration_records.append(record)

        if on_candidate is not None:
            on_candidate(iteration, new_source, record)

        status = "accepted" if accepted else "rejected (rollback)"
        if verbose:
            bonus_str = f" +g={granularity_bonus:.4f}" if granularity_bonus > 0 else ""
            print(
                f"    Stage 2 [iter {iteration}]: score={new_sc.composite:.4f}{bonus_str} "
                f"eff={effective_score:.4f} "
                f"(cov={new_sc.semantic_coverage:.3f} "
                f"nr={new_sc.non_redundancy:.3f} "
                f"eu={new_sc.element_utilization:.3f}) — {status}"
            )

        if accepted:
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
                if verbose:
                    print(
                        f"    Stage 2: plateau stop at iteration {iteration} "
                        f"({plateau_counter} consecutive accepted iterations "
                        f"with improvement < {plateau_min_improvement})"
                    )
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
        chain=chain,
        iterations=iteration_records,
    )


def _run_iteration(
    *,
    system_prompt: str,
    skill_document: str,
    current_contract: str | None,
    permitted_imports: frozenset[str],
    max_retries: int,
    iteration: int,
    verbose: bool,
) -> str | None:
    """Run one synthesis iteration with up to *max_retries* retry rounds.

    If *current_contract* is ``None``, this is a cold-start synthesis.
    Otherwise, this is a review iteration that refines the given contract.
    """
    if current_contract is None:
        user_prompt = USER_PROMPT_TEMPLATE.format(
            skill_document=skill_document,
        )
    else:
        user_prompt = REVIEW_PROMPT_TEMPLATE.format(
            skill_document=skill_document,
            current_contract=current_contract,
        )

    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    mode = "review" if current_contract else "seed"
    for attempt in range(1 + max_retries):
        label = f"iter {iteration} ({mode})" + (
            "" if attempt == 0 else f" retry {attempt}/{max_retries}"
        )
        if verbose:
            print(f"    Stage 2 [{label}]: calling LLM...")

        response = llm.chat_completion(messages, verbose=verbose)
        source = extract_python_source(response)

        if verbose:
            print(f"    Stage 2 [{label}]: extracted {len(source)}ch")

        errors = run_checker(source, permitted_imports=permitted_imports)
        if not errors:
            if verbose:
                print(f"    Stage 2 [{label}]: validation PASSED")
            return source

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

    if verbose:
        print(f"    Stage 2 [iter {iteration}]: exhausted retries, no valid candidate")
    return None


def _diff_to_dict(diff: DiffResult) -> dict[str, Any]:
    return {
        "added": [list(p) for p in diff.added],
        "removed": [list(p) for p in diff.removed],
        "retained": [list(p) for p in diff.retained],
        "renamed": diff.renamed,
        "counts": diff.counts,
    }
