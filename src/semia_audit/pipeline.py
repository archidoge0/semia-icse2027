"""Pipeline orchestrator — dispatches stages 1-3 over a skill list."""

from __future__ import annotations

from collections import deque
from concurrent.futures import (
    FIRST_COMPLETED,
    BrokenExecutor,
    ProcessPoolExecutor,
    ThreadPoolExecutor,
    wait,
)
from dataclasses import dataclass, field
import gc
import json
import os
import sys
import time
import traceback
from pathlib import Path

from .checkpoint import ResultConflict, atomic_write

SKILLS_ROOT = Path("resources/skills/skills")
OUTPUT_ROOT = Path("output/stages")


@dataclass
class StageDispatchResult:
    succeeded_skills: list[str] = field(default_factory=list)
    failed_errors: list[tuple[str, str]] = field(default_factory=list)

    @property
    def succeeded(self) -> int:
        return len(self.succeeded_skills)

    @property
    def failed(self) -> int:
        return len(self.failed_errors)

    @property
    def processed(self) -> int:
        return self.succeeded + self.failed


@dataclass
class _SkillWorkItem:
    skill_id: str
    next_stage_index: int = 0


def _derive_run_id(skill: str | None, scope_path: str | None) -> str:
    """Derive a unique run id from the invocation parameters.

    Scope file    -> scope file stem  (e.g. ``dev_mini_dataset``)
    Single skill  -> ``owner__slug``  (e.g. ``0xraini__nightly-build``)
    """
    if scope_path:
        return Path(scope_path).stem
    if skill:
        owner, slug = skill.split("/", 1)
        return f"{owner}__{slug}"
    raise ValueError("Either --skill or --scope is required")


def run_stages(
    *,
    stage_spec: str,
    skill: str | None,
    scope_path: str | None,
    verbose: bool,
    max_concurrency: int | None = None,
    retry_rounds: int | None = None,
    output_root: str | None = None,
    force: bool = False,
) -> None:
    stages = _parse_stage_spec(stage_spec)
    if force and 2 in stages and os.getenv("SEMIA_AUDIT_STAGE2_RESUME_FROM") is not None:
        raise ValueError("--force and SEMIA_AUDIT_STAGE2_RESUME_FROM are mutually exclusive")
    skill_ids = _resolve_skills(skill, scope_path)
    run_id = _derive_run_id(skill, scope_path)
    root = Path(output_root) if output_root else OUTPUT_ROOT
    output_dir = root / run_id
    output_dir.mkdir(parents=True, exist_ok=True)

    if verbose:
        print(f"Run id: {run_id}  output: {output_dir}")

    if len(stages) > 1 and len(skill_ids) > 1:
        _run_stages_batched(
            stages,
            skill_ids,
            output_dir,
            verbose,
            max_concurrency=max_concurrency,
            retry_rounds=retry_rounds,
            force=force,
        )
        return

    for stage in stages:
        result = _execute_stage(
            stage,
            skill_ids,
            output_dir,
            verbose,
            max_concurrency=max_concurrency,
            retry_rounds=retry_rounds,
            force=force,
        )
        _report_stage_result(stage, output_dir, result, verbose)
        if result.failed:
            break


def _parse_stage_spec(spec: str) -> list[int]:
    if spec == "all":
        return [1, 2, 3]
    return [int(spec.strip())]


def _resolve_skills(skill: str | None, scope_path: str | None) -> list[str]:
    if skill:
        return [skill]
    if scope_path:
        path = Path(scope_path)
        if not path.exists():
            raise FileNotFoundError(f"Scope file not found: {path}")
        return [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]
    raise ValueError("Either --skill or --scope is required")


def _run_stages_batched(
    stages: list[int],
    skill_ids: list[str],
    output_dir: Path,
    verbose: bool,
    *,
    max_concurrency: int | None,
    retry_rounds: int | None,
    force: bool = False,
) -> None:
    batch_size = _resolve_batch_size(stages, len(skill_ids), override=max_concurrency)
    max_retry_rounds = _resolve_global_retry_rounds(stages, override=retry_rounds)

    stage_results = {stage: StageDispatchResult() for stage in stages}
    pending = deque(_SkillWorkItem(skill_id=sid) for sid in skill_ids)
    round_index = 0

    while pending:
        round_index += 1
        retry_queue: deque[_SkillWorkItem] = deque()
        batch_total = (len(pending) + batch_size - 1) // batch_size

        if verbose:
            round_desc = f"round {round_index}"
            if max_retry_rounds:
                round_desc += f"/{max_retry_rounds + 1}"
            print(
                f"Batch pipeline: {round_desc}, {len(pending)} queued, "
                f"batch_size={batch_size}"
            )

        for batch_index in range(batch_total):
            batch: list[_SkillWorkItem] = []
            while pending and len(batch) < batch_size:
                batch.append(pending.popleft())

            if verbose:
                names = ", ".join(item.skill_id for item in batch[:3])
                suffix = "" if len(batch) <= 3 else ", ..."
                print(
                    f"  Batch {batch_index + 1}/{batch_total}: "
                    f"{len(batch)} skill(s) [{names}{suffix}]"
                )

            active = batch
            for stage_index, stage in enumerate(stages):
                stage_items = [
                    item for item in active if item.next_stage_index <= stage_index
                ]
                if not stage_items:
                    continue

                stage_skill_ids = [item.skill_id for item in stage_items]
                result = _execute_stage(
                    stage,
                    stage_skill_ids,
                    output_dir,
                    verbose,
                    max_concurrency=max_concurrency,
                    retry_rounds=0,
                    force=force,
                )
                _merge_stage_result(stage_results[stage], result)

                succeeded = set(result.succeeded_skills)
                failed = {skill_id for skill_id, _ in result.failed_errors}

                next_active: list[_SkillWorkItem] = []
                for item in active:
                    if item.skill_id not in stage_skill_ids:
                        next_active.append(item)
                        continue
                    if item.skill_id in succeeded:
                        item.next_stage_index = stage_index + 1
                        next_active.append(item)
                        continue
                    if item.skill_id not in failed:
                        raise RuntimeError(
                            f"Internal pipeline error: missing stage result for {item.skill_id}"
                        )
                    if round_index <= max_retry_rounds:
                        retry_queue.append(item)

                active = [
                    item for item in next_active if item.next_stage_index > stage_index
                ]

        pending = retry_queue

    for stage in stages:
        _report_stage_result(stage, output_dir, stage_results[stage], verbose)


def _resolve_max_tasks_per_child(stage: int) -> int | None:
    env_key = f"SEMIA_AUDIT_STAGE{stage}_MAX_TASKS_PER_CHILD"
    val = os.environ.get(env_key)
    if val is not None:
        return max(1, int(val))
    if stage == 2:
        return 1
    return None


def _make_executor(
    stage: int,
    max_workers: int,
) -> ThreadPoolExecutor | ProcessPoolExecutor:
    max_tasks = _resolve_max_tasks_per_child(stage)
    if max_tasks is not None:
        return ProcessPoolExecutor(
            max_workers=max_workers,
            max_tasks_per_child=max_tasks,
        )
    return ThreadPoolExecutor(max_workers=max_workers)


def _execute_stage(
    stage: int,
    skill_ids: list[str],
    output_dir: Path,
    verbose: bool,
    *,
    max_concurrency: int | None,
    retry_rounds: int | None,
    force: bool = False,
) -> StageDispatchResult:
    result = StageDispatchResult()
    if not skill_ids:
        return result

    if len(skill_ids) > 1:
        max_conc = _resolve_stage_max_concurrency(
            stage,
            len(skill_ids),
            override=max_concurrency,
        )
        max_retry_rounds = _resolve_stage_retry_rounds(
            stage,
            override=retry_rounds,
        )

        pending = deque(skill_ids)
        round_index = 0
        while pending:
            round_index += 1
            retry_queue: deque[str] = deque()

            if verbose:
                round_desc = f"round {round_index}"
                if max_retry_rounds:
                    round_desc += f"/{max_retry_rounds + 1}"
                print(
                    f"  Stage {stage}: {round_desc}, "
                    f"{len(pending)} queued, workers={max_conc}"
                )

            try:
                with _make_executor(stage, max_conc) as executor:
                    future_to_skill: dict[object, str] = {}

                    def _fill_window() -> None:
                        while pending and len(future_to_skill) < max_conc:
                            skill_id = pending.popleft()
                            future = executor.submit(
                                _run_single, stage, skill_id, output_dir, verbose, force=force
                            )
                            future_to_skill[future] = skill_id

                    _fill_window()

                    while future_to_skill:
                        done, _ = wait(
                            set(future_to_skill),
                            return_when=FIRST_COMPLETED,
                        )
                        for future in done:
                            skill_id = future_to_skill.pop(future)
                            try:
                                future.result()
                                result.succeeded_skills.append(skill_id)
                                if verbose:
                                    print(f"  [{skill_id}] OK")
                            except ResultConflict:
                                raise
                            except Exception as exc:
                                err = str(exc)
                                if round_index <= max_retry_rounds:
                                    retry_queue.append(skill_id)
                                    if verbose:
                                        print(
                                            f"  [{skill_id}] FAIL: {err} "
                                            f"(defer to later round)"
                                        )
                                        traceback.print_exc()
                                else:
                                    result.failed_errors.append((skill_id, err))
                                    if verbose:
                                        print(f"  [{skill_id}] FAIL: {err}")
                                        traceback.print_exc()
                            _fill_window()
            except BrokenExecutor as exc:
                orphaned = list(future_to_skill.values())
                if verbose:
                    print(
                        f"  Stage {stage}: executor crashed "
                        f"({len(orphaned)} in-flight skill(s) lost): {exc}"
                    )
                for sid in orphaned:
                    if round_index <= max_retry_rounds:
                        retry_queue.append(sid)
                    else:
                        result.failed_errors.append(
                            (sid, f"executor crash: {exc}")
                        )
                while pending:
                    sid = pending.popleft()
                    retry_queue.append(sid)

            pending = retry_queue
        return result

    skill_id = skill_ids[0]
    if verbose:
        print(f"  [{skill_id}] Stage {stage} starting...")
    try:
        _run_single(stage, skill_id, output_dir, verbose, force=force)
        result.succeeded_skills.append(skill_id)
        if verbose:
            print(f"  [{skill_id}] OK")
    except ResultConflict:
        raise
    except Exception as exc:
        result.failed_errors.append((skill_id, str(exc)))
        if verbose:
            print(f"  [{skill_id}] FAIL: {exc}")
            traceback.print_exc()
    return result


def _report_stage_result(
    stage: int,
    output_dir: Path,
    result: StageDispatchResult,
    verbose: bool,
) -> None:
    _write_manifest(output_dir, stage, result.succeeded, result.failed)
    stage_label = str(stage)
    print(
        f"Stage {stage_label}: {result.succeeded}/{result.processed} succeeded"
        + (f", {result.failed} failed" if result.failed else "")
    )

    if result.failed_errors and not verbose:
        for sid, err in result.failed_errors[:5]:
            print(f"  FAIL {sid}: {err}")
        if len(result.failed_errors) > 5:
            print(f"  ... and {len(result.failed_errors) - 5} more")


def _merge_stage_result(target: StageDispatchResult, source: StageDispatchResult) -> None:
    # Each retry supersedes the previous outcome for that skill.
    retried = set(source.succeeded_skills) | {sid for sid, _ in source.failed_errors}
    target.succeeded_skills = [s for s in target.succeeded_skills if s not in retried]
    target.failed_errors = [(s, err) for s, err in target.failed_errors if s not in retried]
    target.succeeded_skills.extend(source.succeeded_skills)
    target.failed_errors.extend(source.failed_errors)


def _resolve_batch_size(
    stages: list[int],
    skill_count: int,
    *,
    override: int | None,
) -> int:
    if override is not None:
        return max(1, min(skill_count, override))
    stage_hint = 2 if 2 in stages else stages[0]
    env_key = "SEMIA_AUDIT_BATCH_SIZE"
    if env_key in os.environ:
        return max(1, min(skill_count, int(os.environ[env_key])))
    return _resolve_stage_max_concurrency(stage_hint, skill_count, override=None)


def _resolve_global_retry_rounds(
    stages: list[int],
    *,
    override: int | None,
) -> int:
    if override is not None:
        return max(0, override)
    env_key = "SEMIA_AUDIT_RETRY_ROUNDS"
    if env_key in os.environ:
        return max(0, int(os.environ[env_key]))
    stage_hint = 2 if 2 in stages else stages[0]
    return _resolve_stage_retry_rounds(stage_hint, override=None)


def _resolve_stage_max_concurrency(
    stage: int,
    skill_count: int,
    *,
    override: int | None,
) -> int:
    if override is not None:
        return max(1, min(skill_count, override))
    env_key = f"SEMIA_AUDIT_STAGE{stage}_MAX_CONCURRENCY"
    default = "4" if stage == 2 else "10"
    return max(1, min(skill_count, int(os.environ.get(env_key, default))))


def _resolve_stage_retry_rounds(
    stage: int,
    *,
    override: int | None,
) -> int:
    if override is not None:
        return max(0, override)
    env_key = f"SEMIA_AUDIT_STAGE{stage}_RETRY_ROUNDS"
    return max(0, int(os.environ.get(env_key, "0")))


def _run_single(
    stage: int,
    skill_id: str,
    output_dir: Path,
    verbose: bool,
    *,
    force: bool = False,
) -> None:
    if stage == 1:
        from .stage1_inline import run_stage1

        run_stage1(skill_id, output_dir, force=force)
    elif stage == 2:
        from .stage2_facts import run_stage2

        run_stage2(skill_id, output_dir, verbose=verbose, force=force)
    elif stage == 3:
        from .stage3_detect import run_stage3

        run_stage3(skill_id, output_dir, verbose=verbose, force=force)
    else:
        raise ValueError(f"Unknown stage {stage}")

    from . import llm as _llm_mod
    if _llm_mod._anthropic_client is not None:
        try:
            _llm_mod._anthropic_client.close()
        except Exception:
            pass
        _llm_mod._anthropic_client = None
    _llm_mod._openai_client = None
    _llm_mod._kimi_client = None
    if _llm_mod._httpx_client is not None:
        try:
            _llm_mod._httpx_client.close()
        except Exception:
            pass
        _llm_mod._httpx_client = None
    gc.collect()

    import resource
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform == "darwin":
        rss_mb = rss / 1024 / 1024
    else:
        rss_mb = rss / 1024
    if os.environ.get("SEMIA_AUDIT_MEM_TRACE"):
        print(f"  [mem] pid={os.getpid()} stage={stage} skill={skill_id} rss={rss_mb:.0f}MB")
    rss_limit = int(os.environ.get("SEMIA_AUDIT_WORKER_RSS_LIMIT_MB", "1024"))
    if rss_mb > rss_limit:
        print(
            f"  [mem] pid={os.getpid()} RSS {rss_mb:.0f}MB exceeds "
            f"{rss_limit}MB limit after {skill_id}, forcing exit"
        )
        sys.exit(0)


def _write_manifest(
    output_dir: Path,
    stage: int,
    succeeded: int,
    failed: int,
) -> None:
    total = succeeded + failed
    stage_label = str(stage)
    manifest = {
        "stage": stage_label,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "skills_processed": total,
        "skills_succeeded": succeeded,
        "skills_failed": failed,
    }
    path = output_dir / f"stage{stage_label}_manifest.json"
    if path.exists():
        old = json.loads(path.read_text())
        if all(old.get(k) == v for k, v in manifest.items() if k != "timestamp"):
            return
    atomic_write(path, json.dumps(manifest, indent=2) + "\n")
