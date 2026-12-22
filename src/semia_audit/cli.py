"""Run, explain, and clean SEMIA analysis results."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
    root = Path(__file__).resolve().parents[2]
    load_dotenv(root / ".env")
except ImportError:
    pass

OUTPUT_ROOT = Path("output/stages")

_STAGE_ARTIFACTS: dict[int, list[str]] = {
    1: ["stage1_SKILLS_INLINED.md", "stage1_metadata.json", "stage1_semantic_units.json"],
    2: ["stage2_skill_facts.dl", "stage2_metadata.json", "stage2_measurements.jsonl"],
    3: ["stage3_labels.csv", "stage3_metadata.json", "stage3_witnesses.json"],
}


def _parse_stage_spec(spec: str) -> list[int]:
    """Parse stage spec (1-3 or 'all') into list of stage numbers."""
    spec = spec.strip().lower()
    if spec == "all":
        return [1, 2, 3]
    return [int(spec)]


def _derive_run_id(skill: str | None, scope_path: str | None) -> str:
    if scope_path:
        return Path(scope_path).stem
    if skill:
        owner, slug = skill.split("/", 1)
        return f"{owner}__{slug}"
    raise ValueError("Either --skill or --scope is required")


def _resolve_skills(skill: str | None, scope_path: str | None) -> list[str]:
    """Return list of owner/slug ids from --skill and/or --scope."""
    if scope_path:
        path = Path(scope_path)
        if not path.exists():
            raise FileNotFoundError(f"Scope file not found: {path}")
        all_ids = [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]
        if skill:
            if skill not in all_ids:
                raise ValueError(f"Skill {skill!r} not found in scope {scope_path}")
            return [skill]
        return all_ids
    if skill:
        return [skill]
    raise ValueError("Either --skill or --scope is required")


def _clean_stage(stage: int, skill_id: str, run_dir: Path, verbose: bool) -> None:
    """Remove output files for a single stage and skill."""
    import shutil

    owner, _, slug = skill_id.partition("/")
    if not slug:
        raise ValueError("--skill must be owner/slug (e.g. 4ormund/clawnads)")
    stem = f"{owner}__{slug}"
    skill_dir = run_dir / stem
    if not skill_dir.exists():
        return

    # Artifacts may live directly in skill_dir or in a nested skill_dir/stem
    # subdir (legacy layout). Search both.
    search_roots = [skill_dir]
    nested = skill_dir / stem
    if nested.is_dir():
        search_roots.append(nested)

    removed: list[Path] = []
    artifacts = _STAGE_ARTIFACTS.get(stage, [])
    for root in search_roots:
        for name in artifacts:
            path = root / name
            if path.exists():
                path.unlink()
                removed.append(path)

        if stage == 2:
            failures = root / "stage2_failed_candidates"
            if failures.is_dir():
                shutil.rmtree(failures)
                removed.append(failures)
            for journal in ("stage2_validation_errors.jsonl", "stage2_validation_warnings.jsonl"):
                (root / journal).unlink(missing_ok=True)
            for p in root.glob("stage2_skill_facts_*.dl"):
                p.unlink()
                removed.append(p)

        if stage == 3:
            souffle_dir = root / "stage3_souffle_output"
            if souffle_dir.exists():
                shutil.rmtree(souffle_dir)
                removed.append(souffle_dir)

    # Remove nested dir if now empty
    if nested.is_dir() and not any(nested.iterdir()):
        nested.rmdir()
    # Remove skill dir if now empty
    if skill_dir.is_dir() and not any(skill_dir.iterdir()):
        skill_dir.rmdir()

    if verbose and removed:
        for p in removed:
            print(f"  removed {p}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="semia-audit",
        description="Semia-Audit: facts-based pipeline for AI agent skill security analysis",
    )
    sub = parser.add_subparsers(dest="command")

    run_p = sub.add_parser("run", help="Run pipeline stages")
    run_p.add_argument(
        "--stage",
        required=True,
        help="Stage number (1-3) or 'all'",
    )
    run_p.add_argument("--force", action="store_true",
                       help="Archive existing and dependent stage results in .history before regenerating")
    run_p.add_argument("--skill", help="Single skill id (owner/slug)")
    run_p.add_argument(
        "--scope",
        default=None,
        help="Scope file (one owner/slug per line; default: scope/dev_146.scope)",
    )
    run_p.add_argument("-v", "--verbose", action="store_true")
    run_p.add_argument(
        "--workers",
        type=int,
        default=None,
        help="Max concurrent workers for multi-skill Stage 2/3 runs",
    )
    run_p.add_argument(
        "--retry-rounds",
        type=int,
        default=None,
        help="Retry failed multi-skill Stage 2/3 items in later rounds",
    )
    run_p.add_argument(
        "--output-root",
        default=None,
        help="Override output root directory (default: output/stages)",
    )

    witness = sub.add_parser("witness", help="Export provenance for every cached Stage 3 finding")
    witness.add_argument("--skill", help="Single skill ID (owner/slug)")
    witness.add_argument("--scope", help="Scope of the existing run, optionally filtered by --skill")
    witness.add_argument("--output-root", type=Path, default=OUTPUT_ROOT,
                         help="Root used by the original run (default: output/stages)")

    clean_p = sub.add_parser(
        "clean",
        help="Remove output files for given stage(s) and skill/scope (inverse of run)",
    )
    clean_p.add_argument(
        "--stage",
        required=True,
        help="Stage number (1-3) or 'all'",
    )
    clean_p.add_argument("--skill", help="Single skill id (owner/slug)")
    clean_p.add_argument(
        "--scope",
        default=None,
        help="Scope file (one owner/slug per line; default: scope/dev_146.scope)",
    )
    clean_p.add_argument("-v", "--verbose", action="store_true")
    clean_p.add_argument(
        "--output-root",
        default=None,
        help="Override output root directory (default: output/stages)",
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)
    scope = args.scope
    if not args.skill and not scope:
        scope = "scope/dev_146.scope"

    if args.command == "run":
        from .checkpoint import ResultConflict
        from .pipeline import run_stages

        try:
            run_stages(
                stage_spec=args.stage,
                skill=args.skill,
                scope_path=scope,
                verbose=args.verbose,
                max_concurrency=args.workers,
                retry_rounds=args.retry_rounds,
                output_root=args.output_root,
                force=args.force,
            )
        except ResultConflict as exc:
            parser.error(str(exc))
    elif args.command == "witness":
        from subprocess import TimeoutExpired
        from .checkpoint import ResultConflict
        from .stage3_detect.witness import export_witnesses
        from .stage3_detect.run_souffle import SouffleError

        try:
            run_dir = args.output_root / _derive_run_id(args.skill, scope)
            for sid in _resolve_skills(args.skill, scope):
                print(export_witnesses(sid, run_dir))
        except (OSError, ValueError, ResultConflict, SouffleError, TimeoutExpired) as exc:
            parser.error(str(exc))
    elif args.command == "clean":
        stages = _parse_stage_spec(args.stage)
        skill_ids = _resolve_skills(args.skill, scope)
        run_id = _derive_run_id(args.skill, scope)
        run_dir = (Path(args.output_root) if args.output_root else OUTPUT_ROOT) / run_id
        for sid in skill_ids:
            for s in stages:
                _clean_stage(s, sid, run_dir, args.verbose)
        for s in stages:
            manifest = run_dir / f"stage{s}_manifest.json"
            if manifest.exists():
                manifest.unlink()
                if args.verbose:
                    print(f"  removed {manifest}")
        if 3 in stages:
            for dl in run_dir.glob("skill_*.dl"):
                dl.unlink()
                if args.verbose:
                    print(f"  removed {dl}")
        if args.verbose:
            label = args.skill or args.scope
            print(f"Clean: removed stage {stages} outputs for {len(skill_ids)} skill(s) ({label}) in {run_dir}")
    else:
        parser.print_help()
        sys.exit(1)
