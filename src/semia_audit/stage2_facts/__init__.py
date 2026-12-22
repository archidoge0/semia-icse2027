"""Stage 2: SDL Fact Synthesis.

Reads a Stage 1 inlined skill markdown and synthesizes Souffle SDL facts
via reviewer-chain LLM synthesis with structural validation and scoring.
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path

from .. import llm
from ..checkpoint import archive_results, atomic_write, digest, skill_lock
from . import checkpoint, synthesize
from .diagnostics import FailureRecorder
from .synthesize import SynthesisError, synthesize_facts


def _write_stage2_metadata(
    meta_path: Path,
    *,
    signature: dict,
    pending: str | None,
    skill_id: str,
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
        **signature,
        "skill_id": skill_id,
        "mode": "reviewer",
        "selected_iteration": selected_iteration,
        "first_attempt_valid": first_attempt_valid,
        "chain": chain,
        "iterations": iterations,
        "completed": completed,
        "stop_reason": stop_reason,
    }
    if pending is not None:
        metadata["pending_candidate"] = pending
    atomic_write(meta_path, json.dumps(metadata, indent=2) + "\n")


def run_stage2(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
    force: bool = False,
) -> None:
    """Reuse or resume only verified results in the same skill directory."""
    skill_dir = output_dir / skill_id.replace("/", "__", 1)
    with skill_lock(skill_dir):
        _synthesize(skill_id, skill_dir, verbose, force)


def _synthesize(skill_id: str, skill_dir: Path, verbose: bool, force: bool) -> None:
    started = time.monotonic()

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

    n_iterations = int(os.environ.get("SEMIA_AUDIT_STAGE2_N_ITERATIONS", str(synthesize.DEFAULT_ITERATIONS)))
    max_retries = int(os.environ.get("SEMIA_AUDIT_STAGE2_MAX_RETRIES", str(synthesize.DEFAULT_REPAIRS)))
    incomplete_retries = int(os.environ.get("SEMIA_AUDIT_STAGE2_INCOMPLETE_RETRIES",
                                            str(synthesize.DEFAULT_INCOMPLETE_RETRIES)))
    resume_from_str = os.environ.get("SEMIA_AUDIT_STAGE2_RESUME_FROM")

    if n_iterations < 1 or max_retries < 0 or incomplete_retries < 0:
        raise ValueError("Invalid Stage 2 iteration or retry budget")
    if force and resume_from_str is not None:
        raise ValueError("--force cannot be combined with SEMIA_AUDIT_STAGE2_RESUME_FROM")
    system_prompt = synthesize.build_system_prompt()
    signature = checkpoint.identity(skill_id, skill_document, semantic_units, system_prompt,
                                    n_iterations, max_retries, incomplete_retries)
    if force:
        archive_results(skill_dir, 2)
    prior_iterations, prior_chain, start_from, skip = checkpoint.load(
        skill_dir, signature, skill_document, semantic_units, n_iterations,
        int(resume_from_str) if resume_from_str is not None else None,
    )
    if skip:
        if verbose:
            print(f"    Stage 2: verified completed result for {skill_id}, skipping")
        return
    start_iteration = len(prior_iterations)
    resume_source_iter = prior_chain[-1] if prior_chain else None
    if verbose and start_iteration:
        print(f"    Stage 2: resuming at {start_iteration}, best={resume_source_iter}")

    pending_source = None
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
            signature=signature,
            pending=pending_source,
            skill_id=skill_id,
            selected_iteration=selected_iteration,
            chain=chain,
            iterations=iterations,
            completed=completed,
            stop_reason=stop_reason,
        )

    def _save_candidate(iteration: int, source: str, record: dict) -> None:
        nonlocal n_candidates, pending_source
        pending_source = source
        record["source_sha256"] = digest(source)
        n_candidates += 1

    def _save_progress(
        record: dict,
        selected_iteration: int | None,
        chain: list[int],
        completed: bool,
        stop_reason: str | None,
    ) -> None:
        nonlocal pending_source
        progress_iterations.append(record)
        # Final metadata is written below, after publishing the selected facts.
        _write_metadata(
            selected_iteration,
            chain,
            progress_iterations,
            completed=False,
            stop_reason=stop_reason,
        )

        # Metadata is the commit point. A crash before this file is
        # published can be recovered from its pending_candidate field.
        if pending_source is not None:
            path = skill_dir / f"stage2_skill_facts_{record['iteration']}.dl"
            atomic_write(path, pending_source)
            pending_source = None

    measurement = {"skill_id": skill_id, "model": signature["model"],
                   "provider": signature["provider"], "fingerprint": signature["fingerprint"],
                   "start_iteration": start_iteration}
    with llm.capture_call_metrics() as calls:
        failures = FailureRecorder(skill_dir, skill_id, signature, calls)
        measurement["run_id"] = failures.run_id
        try:
            result = synthesize_facts(
                skill_document,
                semantic_units=semantic_units,
                system_prompt=system_prompt,
                n_iterations=n_iterations,
                max_retries=max_retries,
                incomplete_retries=incomplete_retries,
                on_failure=failures,
                on_warning=failures.record_warnings,
                start_from=start_from,
                start_iteration=start_iteration,
                resume_source_iter=resume_source_iter,
                prior_chain=prior_chain,
                on_candidate=_save_candidate,
                on_iteration=_save_progress,
                verbose=verbose,
            )

            out_path = skill_dir / "stage2_skill_facts.dl"
            if not out_path.exists():
                atomic_write(out_path, result.source)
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
            measurement["status"] = "ok"
        except Exception as exc:
            if (isinstance(exc, llm.IncompleteResponse)
                    and exc.stream_diagnostics.get("stop_reason") == "max_tokens"
                    and checkpoint.finalize_truncated(skill_dir, signature, skill_document,
                                                     semantic_units, failures.run_id)):
                measurement.update(status="ok", stop_reason="truncated", stream=exc.stream_diagnostics)
                return
            if isinstance(exc, SynthesisError):
                _write_metadata(None, [], progress_iterations, completed=False,
                                stop_reason="no_valid_candidate")
            measurement.update(status="failed", error=type(exc).__name__,
                               http_code=getattr(exc, "status_code", None),
                               stream=getattr(exc, "stream_diagnostics", None))
            raise
        finally:
            measurement.update(seconds=round(time.monotonic() - started, 3), calls=calls)
            with (skill_dir / "stage2_measurements.jsonl").open("a", encoding="utf-8") as journal:
                journal.write(json.dumps(measurement) + "\n")


def _load_semantic_units(skill_dir: Path) -> list[dict]:
    path = skill_dir / "stage1_semantic_units.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("units", [])
