#!/usr/bin/env python3
"""Build a scope file containing every skill under resources/skills/skills.

Usage:
  uv run python scripts/scope/build_all_skills_scope.py [--skills-dir DIR] [--out scope/all_skills.scope]
"""

from __future__ import annotations

import argparse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUT = REPO_ROOT / "scope" / "all_skills.scope"


def discover_skill_ids(skills_dir: Path) -> list[str]:
    skill_ids: list[str] = []
    if not skills_dir.is_dir():
        return skill_ids

    for owner_dir in sorted(skills_dir.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            skill_ids.append(f"{owner_dir.name}/{slug_dir.name}")

    return skill_ids


def main() -> None:
    parser = argparse.ArgumentParser(description="Build scope/all_skills.scope from resources/skills/skills")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Root skills directory")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output scope file path")
    args = parser.parse_args()

    skill_ids = discover_skill_ids(args.skills_dir)
    if not skill_ids:
        raise SystemExit(f"No skills found under: {args.skills_dir}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(skill_ids) + "\n", encoding="utf-8")
    print(f"Wrote {len(skill_ids)} skills -> {args.out}")


if __name__ == "__main__":
    main()
