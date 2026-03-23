"""CLI entry-point: ``semia-audit run`` / ``semia-audit clean``."""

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
    2: ["stage2_rough_contract.py", "stage2_metadata.json"],
    3: ["stage3_canonical_contract.py"],
    4: ["stage4_detect_report.json"],
}


def _parse_stage_spec(spec: str) -> list[int]:
    """Parse stage spec (1-4 or 'all') into list of stage numbers."""
    spec = spec.strip().lower()
    if spec == "all":
        return [1, 2, 3, 4]
    return [int(spec)]


def _derive_run_id(skill: str | None, scope_path: str) -> str:
    if skill:
        owner, slug = skill.split("/", 1)
        return f"{owner}__{slug}"
    return Path(scope_path).stem


def _clean_stage(stage: int, skill_id: str, run_dir: Path, verbose: bool) -> None:
    """Remove output files for a single stage and skill."""
    owner, _, slug = skill_id.partition("/")
    if not slug:
        raise ValueError("--skill must be owner/slug (e.g. 4ormund/clawnads)")
    stem = f"{owner}__{slug}"
    skill_dir = run_dir / stem
    if not skill_dir.exists():
        return

    artifacts = _STAGE_ARTIFACTS.get(stage, [])
    removed: list[Path] = []
    for name in artifacts:
        path = skill_dir / name
        if path.exists():
            path.unlink()
            removed.append(path)

    if stage == 2:
        for p in skill_dir.glob("stage2_rough_contract_*.py"):
            p.unlink()
            removed.append(p)

    if verbose and removed:
        for p in removed:
            print(f"  removed {p}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="semia-audit",
        description="Semia-Audit: contract-centric pipeline for AI agent skills",
    )
    sub = parser.add_subparsers(dest="command")

    run_p = sub.add_parser("run", help="Run pipeline stages")
    run_p.add_argument(
        "--stage",
        required=True,
        help="Stage number (1-4) or 'all'",
    )
    run_p.add_argument("--skill", help="Single skill id (owner/slug)")
    run_p.add_argument(
        "--scope",
        default="scope/dev_dataset.scope",
        help="Scope file (one owner/slug per line)",
    )
    run_p.add_argument("-v", "--verbose", action="store_true")

    clean_p = sub.add_parser(
        "clean",
        help="Remove output files for given stage(s) and skill (inverse of run)",
    )
    clean_p.add_argument(
        "--stage",
        required=True,
        help="Stage number (1-4) or 'all'",
    )
    clean_p.add_argument(
        "--skill",
        required=True,
        help="Skill id (owner/slug), e.g. 4ormund/clawnads",
    )
    clean_p.add_argument(
        "--scope",
        default="scope/dev_dataset.scope",
        help="Scope file used during run (determines run directory)",
    )
    clean_p.add_argument("-v", "--verbose", action="store_true")

    args = parser.parse_args()

    if args.command == "run":
        from .pipeline import run_stages

        run_stages(
            stage_spec=args.stage,
            skill=args.skill,
            scope_path=args.scope,
            verbose=args.verbose,
        )
    elif args.command == "clean":
        stages = _parse_stage_spec(args.stage)
        run_id = _derive_run_id(args.skill, args.scope)
        run_dir = OUTPUT_ROOT / run_id
        for s in stages:
            _clean_stage(s, args.skill, run_dir, args.verbose)
        if args.verbose:
            print(f"Clean: removed outputs for stages {stages} ({args.skill}) in {run_dir}")
    else:
        parser.print_help()
        sys.exit(1)
