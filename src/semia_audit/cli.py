"""CLI entry-point: ``semia-audit run`` / ``semia-audit clean``."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Load .env from project root so OPENAI_API_KEY and SEMIA_AUDIT_LLM_MODEL are available
try:
    from dotenv import load_dotenv
    root = Path(__file__).resolve().parents[2]
    load_dotenv(root / ".env")
except ImportError:
    pass

OUTPUT_ROOT = Path("output")


def _parse_stage_spec(spec: str) -> list[int]:
    """Parse stage spec (1-8 or 'all') into list of stage numbers."""
    if spec.strip().lower() == "all":
        return list(range(1, 9))
    return [int(spec)]


def _clean_stage(stage: int, skill_id: str, verbose: bool) -> None:
    """Remove output files for a single stage and skill."""
    owner, _, slug = skill_id.partition("/")
    if not slug:
        raise ValueError("--skill must be owner/slug (e.g. 4ormund/clawnads)")
    stem = f"{owner}__{slug}"
    base = OUTPUT_ROOT / f"stage{stage}"
    removed: list[Path] = []
    for name in (f"{stem}.json", f"{stem}_summary.json"):
        path = base / name
        if path.exists():
            path.unlink()
            removed.append(path)
    if stage == 1:
        md_dir = base / stem
        metadata_path = md_dir / "metadata.json"
        md_path = md_dir / "SKILLS_INLINED.md"
        if metadata_path.exists():
            metadata_path.unlink()
            removed.append(metadata_path)
        if md_path.exists():
            md_path.unlink()
            removed.append(md_path)
        if md_dir.exists():
            md_dir.rmdir()
    if stage == 2:
        stage2_dir = base / stem
        rough_contract_path = stage2_dir / "rough_contract.py"
        if rough_contract_path.exists():
            rough_contract_path.unlink()
            removed.append(rough_contract_path)
        if stage2_dir.exists():
            stage2_dir.rmdir()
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
        help="Stage number (1-8) or 'all'",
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
        help="Stage number (1-8) or 'all'",
    )
    clean_p.add_argument(
        "--skill",
        required=True,
        help="Skill id (owner/slug), e.g. 4ormund/clawnads",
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
        for s in stages:
            _clean_stage(s, args.skill, args.verbose)
        if args.verbose:
            print(f"Clean: removed outputs for stages {stages} ({args.skill})")
    else:
        parser.print_help()
        sys.exit(1)
