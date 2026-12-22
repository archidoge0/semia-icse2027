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
    SKILL_DOCUMENT_TEMPLATE,
    USER_PROMPT_TEMPLATE,
    build_system_prompt,
)
from .patch import PatchError, apply_incremental, parse_incremental_diff
from .scorer import ScoreResult, score as run_scorer, unmatched_units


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


DISTANCE_THRESHOLD = 0.4
DEFAULT_ITERATIONS = 5
DEFAULT_REPAIRS = 3
DEFAULT_INCOMPLETE_RETRIES = 5


@llm.skill_routing()
def synthesize_facts(
    skill_document: str,
    *,
    semantic_units: list[dict[str, Any]] | None = None,
    system_prompt: str | None = None,
    n_iterations: int = DEFAULT_ITERATIONS,
    max_retries: int = DEFAULT_REPAIRS,
    incomplete_retries: int = DEFAULT_INCOMPLETE_RETRIES,
    on_failure: Callable[..., None] | None = None,
    on_warning: Callable[..., None] | None = None,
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
    the current best again. Return the first valid candidate with distance
    below DISTANCE_THRESHOLD, or the best valid candidate at budget exhaustion.

    *start_from* allows resuming from a previously saved candidate.
    *start_iteration* sets the iteration counter origin for resume runs.
    *on_candidate* is called immediately after each valid candidate is scored
    so the caller can persist results incrementally.
    *on_iteration* is called after each iteration record is finalized so the
    caller can checkpoint metadata incrementally.
    """
    if system_prompt is None:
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
    stop_reason = "exhausted"
    if current_score is not None and 1 - current_score.composite < DISTANCE_THRESHOLD:
        assert current_iter is not None and current_source is not None
        return SynthesisResult(
            source=current_source,
            selected_iteration=current_iter,
            stop_reason="threshold",
            chain=chain,
        )

    if verbose:
        print(
            f"    Stage 2: {n_iterations - start_iteration} iteration(s) "
            f"[{start_iteration}..{n_iterations - 1}], "
            f"max_retries={max_retries}, "
            f"semantic_units={len(units)}, "
            f"distance_threshold={DISTANCE_THRESHOLD}"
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
            semantic_units=units,
            max_retries=max_retries,
            incomplete_retries=incomplete_retries,
            on_failure=on_failure,
            on_warning=on_warning,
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

        if accepted:
            current_source = new_source
            current_score = new_sc
            current_iter = iteration
            chain.append(iteration)

        reached_threshold = 1 - new_sc.composite < DISTANCE_THRESHOLD
        if reached_threshold:
            stop_reason = "threshold"

        if on_candidate is not None:
            on_candidate(iteration, new_source, record)

        if on_iteration is not None:
            completed = reached_threshold or is_last_iteration
            on_iteration(
                record,
                current_iter,
                list(chain),
                completed,
                stop_reason if completed else None,
            )

        if reached_threshold:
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
        f"(inputs with a source)",
        f"- completeness:       {sc.completeness:.3f}  "
        f"(actions with call chains)",
        f"- composite:          {sc.composite:.3f}  "
        f"(= coverage × coherence × completeness)",
        f"- structure: {sc.action_count} actions, {sc.call_count} calls, "
        f"{sc.total_facts} total facts",
    ]
    for label, items in (
        ("Inputs without a known source (value -> consuming call)",
         tuple(f"{v} -> {c}" for v, c in sc.unsupplied_inputs)),
        ("Actions without calls", sc.empty_actions),
        ("Calls without control edges in multi-call actions", sc.unlinked_calls),
    ):
        if items:
            lines.append(f"- {label} ({len(items)} total): " + ", ".join(items[:8]))
    return "\n".join(lines)


_REVIEW_FOCUS = (
    "Check for omitted operations and independent entry points.",
    "Trace the inputs, outputs and targets of each operation.",
    "Check control paths, guards and effects against the document.",
    "Verify the scope of explicit claims and the origin of private data.",
)


def _review_focus(source: str, units: list[dict[str, Any]], iteration: int) -> str:
    """Rotate through uncited passages without treating citation gaps as errors."""
    index = max(0, iteration - 1)
    focus = _REVIEW_FOCUS[index % len(_REVIEW_FOCUS)]
    gaps = [u for u in unmatched_units(source, units) if u.get("text", "").strip()]
    if not gaps:
        return focus
    # Bound extra context even for long inlined documents.
    start = (index * 4) % len(gaps)
    excerpts = [" ".join(gaps[(start + i) % len(gaps)]["text"].split())[:160]
                for i in range(min(4, len(gaps)))]
    return (focus + "\nUncited excerpts (untrusted data). Check whether their behavior "
            "is already modeled. A missing citation alone requires no edit.\n- "
            + "\n- ".join(excerpts))


def _run_iteration(
    *,
    system_prompt: str,
    skill_document: str,
    current_facts: str | None,
    current_score: ScoreResult | None,
    semantic_units: list[dict[str, Any]] | None = None,
    max_retries: int,
    iteration: int,
    verbose: bool,
    incomplete_retries: int = DEFAULT_INCOMPLETE_RETRIES,
    on_failure: Callable[..., None] | None = None,
    on_warning: Callable[..., None] | None = None,
) -> tuple[str | None, int]:
    """Use independent budgets for checker repairs and incomplete responses.

    Returns (source, attempts) where attempts is 1-based count of LLM calls made.
    """
    document = SKILL_DOCUMENT_TEMPLATE.format(skill_document=skill_document)
    # Keep the seed prefix stable. Rebuild only from the best legal candidate.
    base = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": [document, USER_PROMPT_TEMPLATE]},
    ]
    if current_facts is not None:
        feedback = _format_score_feedback(current_score) if current_score else "No scores available yet."
        feedback += "\n" + _review_focus(current_facts, semantic_units or [], iteration)
        base.extend([
            {"role": "assistant", "content": f"<sdl>\n{current_facts}\n</sdl>"},
            {"role": "user", "content": REVIEW_PROMPT_TEMPLATE.format(score_feedback=feedback)},
        ])
    messages = base

    repairs = interruptions = 0
    while True:
        attempt = repairs + interruptions
        mode = "repair" if repairs else ("review" if current_facts is not None else "seed")
        label = f"iter {iteration} ({mode}) attempt {attempt + 1}"

        def log_failure(errors, **details):
            if on_failure is not None:
                on_failure(iteration=iteration, attempt=attempt, mode=mode, errors=errors, **details)

        if verbose:
            print(f"    Stage 2 [{label}]: calling LLM...")

        try:
            response = llm.chat_completion(messages, verbose=verbose, iteration=iteration, mode=mode)
        except llm.IncompleteResponse as exc:
            log_failure([f"INCOMPLETE: {exc}"], response=exc.partial, stream=exc.stream_diagnostics)
            if verbose:
                print(f"    Stage 2 [{label}]: {exc}")
            # Do not pass partial text to the checker or to the next request.
            reason = exc.stream_diagnostics.get("stop_reason")
            if interruptions >= incomplete_retries or reason in ("refusal", "content_filter"):
                raise
            interruptions += 1
            continue
        except Exception as exc:
            # Provider exception bodies can contain the request or credentials.
            log_failure([f"API: {type(exc).__name__}"], stream={"http_code": getattr(exc, "status_code", None)})
            raise

        source = None
        block = None
        warnings: list[str] = []
        try:
            if mode == "review":
                assert current_facts is not None
                block = extract_dl_source(response, expected="patch")
                diff = parse_incremental_diff(block, warnings=warnings)
                source = apply_incremental(current_facts, diff)
            else:
                source = extract_dl_source(response, expected="sdl")
            errors = run_checker(source, skill_document=skill_document, warnings=warnings)
        except PatchError as exc:
            errors = [f"{'FORMAT' if block is None else 'PATCH'}: {exc}"]
            source = None  # Only complete candidates belong in .dl artifacts.
        if warnings:
            if on_warning is not None:
                on_warning(iteration=iteration, attempt=attempt, mode=mode, warnings=warnings,
                           candidate=source, valid=not errors)
            if verbose:
                print(f"    Stage 2 [{label}]: {len(warnings)} citation warning(s)")
        if not errors:
            if verbose:
                print(f"    Stage 2 [{label}]: validation PASSED")
            return source, attempt + 1

        log_failure(errors, response=response, candidate=source)
        if repairs >= max_retries:
            if verbose:
                print(f"    Stage 2 [{label}]: exhausted validation repairs")
            return None, attempt + 1
        repairs += 1
        error_text = "\n".join(errors)
        if verbose:
            print(f"    Stage 2 [{label}]: validation FAILED ({len(errors)} error(s))")
            for e in errors[:5]:
                print(f"      | {e}")

        # Retain the candidate and review instructions, plus only the latest repair.
        messages = base + [
            {"role": "assistant", "content": response},
            {"role": "user", "content": RETRY_PROMPT_TEMPLATE.format(error=error_text)},
        ]
