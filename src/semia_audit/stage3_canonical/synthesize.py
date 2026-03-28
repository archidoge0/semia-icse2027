"""Stage 3 synthesis iteration loop: LLM -> extract -> validate -> refine."""

from __future__ import annotations

from typing import Callable

from .. import llm
from . import checker
from .extract import extract_python_source
from .prompts import (
    CRITIQUE_PROMPT_TEMPLATE,
    REFINE_PROMPT_TEMPLATE,
    RETRY_PROMPT_TEMPLATE,
    USER_PROMPT_TEMPLATE,
    build_system_prompt,
)


class SynthesisError(Exception):
    """Raised when synthesis fails after all retries are exhausted."""


def synthesize_canonical(
    rough_source: str,
    *,
    max_retries: int = 3,
    max_refinements: int = 10,
    on_candidate: Callable[[int, str], None] | None = None,
    verbose: bool = False,
) -> str:
    """Synthesize a canonical contract from a rough contract source.

    Phase 1: generate a candidate that passes compile + DSL check (up to
    *max_retries* error-feedback retries).

    Phase 2: self-critique refinement loop (up to *max_refinements* rounds).
    Each round asks the LLM to critique its own output against semantic
    principles, then revise.  The loop stops early when the LLM reports
    "No issues found" or the DSL check fails on the revised version.

    *on_candidate* is called with ``(iteration_index, source)`` every time a
    valid candidate is produced (phase 1 initial = 0, each accepted
    refinement increments).

    Returns the final validated source, or raises ``SynthesisError``.
    """
    candidate_index = 0

    source = _phase1_generate(rough_source, max_retries=max_retries, verbose=verbose)
    if on_candidate is not None:
        on_candidate(candidate_index, source)

    source = _phase2_refine(
        source,
        rough_source,
        max_refinements=max_refinements,
        start_index=candidate_index + 1,
        on_candidate=on_candidate,
        verbose=verbose,
    )
    return source


# ---------------------------------------------------------------------------
# Phase 1: generate + validate
# ---------------------------------------------------------------------------

def _phase1_generate(
    rough_source: str,
    *,
    max_retries: int,
    verbose: bool,
) -> str:
    system_prompt = build_system_prompt()
    user_prompt = USER_PROMPT_TEMPLATE.format(rough_contract=rough_source)

    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    if verbose:
        print(
            f"    Stage 3 phase 1: system_prompt={len(system_prompt)}ch  "
            f"rough_contract={len(rough_source)}ch  max_retries={max_retries}"
        )

    last_error: str = ""

    for attempt in range(1 + max_retries):
        label = "initial" if attempt == 0 else f"retry {attempt}/{max_retries}"
        if verbose:
            print(f"    Stage 3 phase 1 [{label}]: calling LLM...")

        response = llm.chat_completion(messages, verbose=verbose)
        source = extract_python_source(response)

        if verbose:
            print(f"    Stage 3 phase 1 [{label}]: extracted {len(source)}ch Python source")

        error = _validate(source)
        if error is None:
            if verbose:
                print(f"    Stage 3 phase 1 [{label}]: validation PASSED")
            return source

        last_error = error
        if verbose:
            print(f"    Stage 3 phase 1 [{label}]: validation FAILED")
            for line in error.splitlines()[:8]:
                print(f"      | {line}")

        messages.append({"role": "assistant", "content": response})
        messages.append({
            "role": "user",
            "content": RETRY_PROMPT_TEMPLATE.format(error=error),
        })

    raise SynthesisError(
        f"Stage 3 phase 1 failed after {max_retries} retries. "
        f"Last error:\n{last_error}"
    )


# ---------------------------------------------------------------------------
# Phase 2: self-critique refinement
# ---------------------------------------------------------------------------

_NO_ISSUES_SENTINEL = "no issues found"


def _phase2_refine(
    source: str,
    rough_source: str,
    *,
    max_refinements: int,
    start_index: int,
    on_candidate: Callable[[int, str], None] | None,
    verbose: bool,
) -> str:
    if max_refinements <= 0:
        return source

    system_prompt = build_system_prompt()

    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": USER_PROMPT_TEMPLATE.format(rough_contract=rough_source)},
        {"role": "assistant", "content": source},
    ]

    candidate_index = start_index

    if verbose:
        print(f"    Stage 3 phase 2: starting self-critique refinement (max {max_refinements} rounds)")

    for rnd in range(1, max_refinements + 1):
        if verbose:
            print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: requesting critique...")

        messages.append({"role": "user", "content": CRITIQUE_PROMPT_TEMPLATE})
        critique = llm.chat_completion(messages, verbose=verbose)
        messages.append({"role": "assistant", "content": critique})

        if verbose:
            preview = critique[:200].replace("\n", " ")
            print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: critique: {preview}...")

        if _NO_ISSUES_SENTINEL in critique.lower():
            if verbose:
                print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: no issues found, stopping")
            break

        if verbose:
            print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: requesting revision...")

        messages.append({"role": "user", "content": REFINE_PROMPT_TEMPLATE})
        response = llm.chat_completion(messages, verbose=verbose)
        revised = extract_python_source(response)
        messages.append({"role": "assistant", "content": response})

        error = _validate(revised)
        if error is not None:
            if verbose:
                print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: revised version FAILED validation, keeping previous")
                for line in error.splitlines()[:4]:
                    print(f"      | {line}")
            continue

        if verbose:
            print(f"    Stage 3 phase 2 [round {rnd}/{max_refinements}]: revised version PASSED validation, accepted")
        source = revised
        if on_candidate is not None:
            on_candidate(candidate_index, source)
        candidate_index += 1

    return source


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def _validate(source: str) -> str | None:
    """Return None on success or an error string on failure."""
    try:
        compile(source, "<stage3>", "exec")
    except SyntaxError as exc:
        return f"SyntaxError: {exc}"

    result = checker.check(source)
    if not result.ok:
        return result.format_errors()
    return None
