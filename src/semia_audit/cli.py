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
    2: ["stage2_skill_facts.dl", "stage2_metadata.json"],
    3: ["stage3_labels.csv"],
}


def _parse_stage_spec(spec: str) -> list[int]:
    """Parse stage spec (1-3 or 'all') into list of stage numbers."""
    spec = spec.strip().lower()
    if spec == "all":
        return [1, 2, 3]
    return [int(spec)]


def _derive_run_id(skill: str | None, scope_path: str) -> str:
    if skill:
        owner, slug = skill.split("/", 1)
        return f"{owner}__{slug}"
    return Path(scope_path).stem


def _resolve_skills(skill: str | None, scope_path: str) -> list[str]:
    """Return list of owner/slug ids from --skill or --scope."""
    if skill:
        return [skill]
    path = Path(scope_path)
    if not path.exists():
        raise FileNotFoundError(f"Scope file not found: {path}")
    return [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]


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
    run_p.add_argument("--skill", help="Single skill id (owner/slug)")
    run_p.add_argument(
        "--scope",
        default="scope/dev_dataset.scope",
        help="Scope file (one owner/slug per line)",
    )
    run_p.add_argument("-v", "--verbose", action="store_true")
    run_p.add_argument(
        "--output-root",
        default=None,
        help="Override output root directory (default: output/stages)",
    )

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
        default="scope/dev_dataset.scope",
        help="Scope file (one owner/slug per line)",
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
            output_root=args.output_root,
        )
    elif args.command == "clean":
        stages = _parse_stage_spec(args.stage)
        skill_ids = _resolve_skills(args.skill, args.scope)
        run_id = _derive_run_id(args.skill, args.scope)
        run_dir = OUTPUT_ROOT / run_id
        for sid in skill_ids:
            for s in stages:
                _clean_stage(s, sid, run_dir, args.verbose)
        # Remove run-level manifests and Souffle rule copies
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
