"""Prepare detector input from Stage 2 iteration 0 (no-iteration baseline)."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


def _derive_run_id(skill: str | None, scope_path: str | None) -> str:
    if scope_path:
        return Path(scope_path).stem
    if skill:
        return skill.replace("/", "__")
    raise ValueError("Either --skill or --scope is required")


def _resolve_skills(skill: str | None, scope_path: str | None) -> list[str]:
    if scope_path:
        path = Path(scope_path)
        if not path.exists():
            raise FileNotFoundError(f"Scope file not found: {path}")
        skill_ids = [
            line.strip()
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        if skill:
            if skill not in skill_ids:
                raise ValueError(f"Skill {skill!r} not found in scope {scope_path}")
            return [skill]
        return skill_ids
    if skill:
        return [skill]
    raise ValueError("Either --skill or --scope is required")


def _candidate_path(
    skill_dir: Path, iteration: int | None
) -> tuple[Path, int] | None:
    idx = iteration if iteration is not None else 0

    if idx == 0:
        meta_path = skill_dir / "stage2_metadata.json"
        if not meta_path.exists():
            return None
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get("first_attempt_valid") is not True:
            return None

    path = skill_dir / f"stage2_skill_facts_{idx}.dl"
    if not path.exists():
        return None

    return path, idx


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Copy Stage 2 iteration 0 output into "
            "stage2_skill_facts.dl for Stage 3 detection. "
            "Skills whose first attempt failed or whose _0.dl is missing are skipped."
        ),
    )
    parser.add_argument("--skill", help="Single skill id (owner/slug)")
    parser.add_argument("--scope", help="Scope file (one owner/slug per line)")
    parser.add_argument(
        "--output-root",
        default="output/ablation_iteration",
        help="Output root containing Stage 2 artifacts",
    )
    parser.add_argument(
        "--iteration",
        type=int,
        default=None,
        help="Specific Stage 2 iteration to use (default: iteration 0 only)",
    )
    parser.add_argument("--run-stage3", action="store_true",
                        help="Run the detector only on successfully prepared inputs")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    skill_ids = _resolve_skills(args.skill, args.scope)
    run_dir = Path(args.output_root) / _derive_run_id(args.skill, args.scope)

    prepared = []
    for skill_id in skill_ids:
        owner, sep, slug = skill_id.partition("/")
        if not sep or not slug:
            raise ValueError("--skill entries must be owner/slug")

        skill_dir = run_dir / f"{owner}__{slug}"
        if not skill_dir.exists():
            raise FileNotFoundError(f"Skill output directory not found: {skill_dir}")

        for stale in ("stage2_skill_facts.dl", "stage3_labels.csv", "stage3_metadata.json"):
            (skill_dir / stale).unlink(missing_ok=True)
        result = _candidate_path(skill_dir, args.iteration)
        if result is None:
            if args.verbose:
                print(f"  skipped {skill_id}: first attempt invalid or _0.dl missing")
            continue
        src, used_iteration = result
        dst = skill_dir / "stage2_skill_facts.dl"
        shutil.copy2(src, dst)
        prepared.append(skill_id)

        if args.verbose:
            print(f"  prepared {dst} from iteration {used_iteration} ({src.name})")

    print(
        "Prepared detector input from "
        f"iteration {args.iteration if args.iteration is not None else 0} "
        f"for {len(prepared)}/{len(skill_ids)} skill(s) in {run_dir}"
    )

    if args.run_stage3:
        from semia_audit.pipeline import run_stages

        # Keep the scope stem so Stage 3 resolves the same output directory.
        subset = run_dir / f"{run_dir.name}.scope"
        subset.write_text("".join(f"{sid}\n" for sid in prepared))
        if not prepared:
            return
        run_stages(stage_spec="3", skill=None, scope_path=str(subset),
                   output_root=args.output_root, verbose=args.verbose)


if __name__ == "__main__":
    main()
