"""Pipeline orchestrator — dispatches stages 1-8 over a skill list."""

from __future__ import annotations

import json
import time
import traceback
from pathlib import Path


SKILLS_ROOT = Path("resources/skills/skills")


def run_stages(
    *,
    stage_spec: str,
    skill: str | None,
    scope_path: str,
    verbose: bool,
) -> None:
    stages = _parse_stage_spec(stage_spec)
    skill_ids = _resolve_skills(skill, scope_path)

    for stage in stages:
        _dispatch_stage(stage, skill_ids, verbose)


def _parse_stage_spec(spec: str) -> list[int]:
    if spec == "all":
        return list(range(1, 9))
    return [int(spec)]


def _resolve_skills(skill: str | None, scope_path: str) -> list[str]:
    if skill:
        return [skill]
    path = Path(scope_path)
    if not path.exists():
        raise FileNotFoundError(f"Scope file not found: {path}")
    return [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]


def _dispatch_stage(
    stage: int,
    skill_ids: list[str],
    verbose: bool,
) -> None:
    output_dir = Path(f"output/stage{stage}")
    output_dir.mkdir(parents=True, exist_ok=True)

    succeeded = 0
    failed = 0
    errors: list[tuple[str, str]] = []
    total_items = 0
    covered_items = 0

    for skill_id in skill_ids:
        try:
            if stage == 1:
                from .stage1_inline import run_stage1

                run_stage1(skill_id, output_dir, verbose=verbose)
            elif stage == 2:
                from .stage2_blockstream import run_stage2

                run_stage2(skill_id, output_dir, verbose=verbose)
            elif stage == 3:
                from .stage3_regions import run_stage3

                result = run_stage3(skill_id, output_dir, verbose=verbose)
                n_regions = sum(len(r.block_ids) for r in result.regions)
                n_unresolved = len(result.unresolved)
                total_items += n_regions + n_unresolved
                covered_items += n_regions
            else:
                raise NotImplementedError(f"Stage {stage} not yet implemented")
            succeeded += 1
            if verbose:
                print(f"  OK  {skill_id}")
        except Exception as exc:
            failed += 1
            errors.append((skill_id, str(exc)))
            if verbose:
                print(f"  FAIL {skill_id}: {exc}")
                traceback.print_exc()

    coverage = None
    if stage >= 3 and total_items > 0:
        coverage = {
            "total_items": total_items,
            "covered_by_heuristic": covered_items,
            "unresolved": total_items - covered_items,
            "coverage_pct": round(covered_items / total_items * 100, 2),
        }
    _write_manifest(output_dir, stage, succeeded, failed, coverage)
    total = succeeded + failed
    pct_str = f" (coverage {coverage['coverage_pct']}%)" if coverage else ""
    print(
        f"Stage {stage}: {succeeded}/{total} succeeded"
        + (f", {failed} failed" if failed else "")
        + pct_str
    )

    if errors and not verbose:
        for sid, err in errors[:5]:
            print(f"  FAIL {sid}: {err}")
        if len(errors) > 5:
            print(f"  ... and {len(errors) - 5} more")


def _write_manifest(
    output_dir: Path,
    stage: int,
    succeeded: int,
    failed: int,
    coverage: dict[str, int | float] | None = None,
) -> None:
    total = succeeded + failed
    manifest = {
        "stage": stage,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "skills_processed": total,
        "skills_succeeded": succeeded,
        "skills_failed": failed,
        "heuristic_coverage": coverage
        or {
            "total_items": total,
            "covered_by_heuristic": total,
            "unresolved": 0,
            "coverage_pct": 100.0,
        },
    }
    (output_dir / "_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
