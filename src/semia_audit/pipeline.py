"""Pipeline orchestrator — dispatches stages 1-3 over a skill list."""

from __future__ import annotations

import json
import os
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path


SKILLS_ROOT = Path("resources/skills/skills")
OUTPUT_ROOT = Path("output/stages")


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
    output_root: str | None = None,
) -> None:
    stages = _parse_stage_spec(stage_spec)
    skill_ids = _resolve_skills(skill, scope_path)
    run_id = _derive_run_id(skill, scope_path)
    root = Path(output_root) if output_root else OUTPUT_ROOT
    output_dir = root / run_id
    output_dir.mkdir(parents=True, exist_ok=True)

    if verbose:
        print(f"Run id: {run_id}  output: {output_dir}")

    for stage in stages:
        _dispatch_stage(stage, skill_ids, output_dir, verbose)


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


def _dispatch_stage(
    stage: int,
    skill_ids: list[str],
    output_dir: Path,
    verbose: bool,
) -> None:
    succeeded = 0
    failed = 0
    errors: list[tuple[str, str]] = []

    if stage in (2, 3) and len(skill_ids) > 1:
        env_key = f"SEMIA_AUDIT_STAGE{stage}_MAX_CONCURRENCY"
        max_conc = max(
            1,
            min(len(skill_ids), int(os.environ.get(env_key, "10"))),
        )
        with ThreadPoolExecutor(max_workers=max_conc) as executor:
            future_to_skill = {
                executor.submit(
                    _run_single, stage, skill_id, output_dir, verbose
                ): skill_id
                for skill_id in skill_ids
            }
            for future in as_completed(future_to_skill):
                skill_id = future_to_skill[future]
                try:
                    future.result()
                    succeeded += 1
                    if verbose:
                        print(f"  [{skill_id}] OK")
                except Exception as exc:
                    failed += 1
                    errors.append((skill_id, str(exc)))
                    if verbose:
                        print(f"  [{skill_id}] FAIL: {exc}")
                        traceback.print_exc()
    else:
        for skill_id in skill_ids:
            if verbose:
                print(f"  [{skill_id}] Stage {stage} starting...")
            try:
                _run_single(stage, skill_id, output_dir, verbose)
                succeeded += 1
                if verbose:
                    print(f"  [{skill_id}] OK")
            except Exception as exc:
                failed += 1
                errors.append((skill_id, str(exc)))
                if verbose:
                    print(f"  [{skill_id}] FAIL: {exc}")
                    traceback.print_exc()

    _write_manifest(output_dir, stage, succeeded, failed)
    stage_label = str(stage)
    total = succeeded + failed
    print(
        f"Stage {stage_label}: {succeeded}/{total} succeeded"
        + (f", {failed} failed" if failed else "")
    )

    if errors and not verbose:
        for sid, err in errors[:5]:
            print(f"  FAIL {sid}: {err}")
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more")


def _run_single(
    stage: int,
    skill_id: str,
    output_dir: Path,
    verbose: bool,
) -> None:
    if stage == 1:
        from .stage1_inline import run_stage1

        run_stage1(skill_id, output_dir)
    elif stage == 2:
        from .stage2_facts import run_stage2

        run_stage2(skill_id, output_dir, verbose=verbose)
    elif stage == 3:
        from .stage3_detect import run_stage3

        run_stage3(skill_id, output_dir, verbose=verbose)
    else:
        raise ValueError(f"Unknown stage {stage}")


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
    (output_dir / f"stage{stage_label}_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
