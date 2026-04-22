"""Remove pipeline ablation outputs for a selected skill or scope."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


AGGREGATE_ARTIFACTS = ("all_labels.csv", "ablation_summary.json")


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
        skill_ids = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if skill:
            if skill not in skill_ids:
                raise ValueError(f"Skill {skill!r} not found in scope {scope_path}")
            return [skill]
        return skill_ids
    if skill:
        return [skill]
    raise ValueError("Either --skill or --scope is required")


def _label(skill: str | None, scope_path: str | None) -> str:
    if skill and scope_path:
        return f"{skill} in {scope_path}"
    return skill or scope_path or "<unknown>"


def _remove_skill_dir(skill_id: str, run_dir: Path) -> list[Path]:
    owner, sep, slug = skill_id.partition("/")
    if not sep or not slug:
        raise ValueError("--skill entries must be owner/slug")

    skill_dir = run_dir / f"{owner}__{slug}"
    if not skill_dir.exists():
        return []

    shutil.rmtree(skill_dir)
    return [skill_dir]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Remove pipeline ablation outputs for a selected skill or scope",
    )
    parser.add_argument("--skill", help="Single skill id (owner/slug)")
    parser.add_argument("--scope", help="Scope file (one owner/slug per line)")
    parser.add_argument(
        "--output-root",
        default="output/ablation_pipeline",
        help="Pipeline ablation output root (default: output/ablation_pipeline)",
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    skill_ids = _resolve_skills(args.skill, args.scope)
    run_dir = Path(args.output_root) / _derive_run_id(args.skill, args.scope)

    removed: list[Path] = []
    for skill_id in skill_ids:
        removed.extend(_remove_skill_dir(skill_id, run_dir))

    for name in AGGREGATE_ARTIFACTS:
        artifact = run_dir / name
        if artifact.exists():
            artifact.unlink()
            removed.append(artifact)

    if run_dir.is_dir() and not any(run_dir.iterdir()):
        run_dir.rmdir()
        removed.append(run_dir)

    if args.verbose:
        for path in removed:
            print(f"  removed {path}")

    print(
        "Clean: removed pipeline ablation outputs "
        f"for {len(skill_ids)} skill(s) ({_label(args.skill, args.scope)}) in {run_dir}"
    )


if __name__ == "__main__":
    main()
