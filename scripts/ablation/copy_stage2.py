"""Copy stage2 artifacts from the main audit output to another root."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--scope")
    group.add_argument("--skill")
    parser.add_argument("--src-root", default="output/stages")
    parser.add_argument("--dst-root", required=True)
    args = parser.parse_args()

    if args.scope:
        run_id = Path(args.scope).stem
    else:
        run_id = args.skill.replace("/", "__")

    src = Path(args.src_root) / run_id
    dst = Path(args.dst_root) / run_id
    dst.mkdir(parents=True, exist_ok=True)

    artifacts = [
        "stage2_skill_facts.dl",
        "stage2_metadata.json",
    ]

    copied = 0
    for d in sorted(src.iterdir()):
        if not d.is_dir():
            continue
        td = dst / d.name
        td.mkdir(exist_ok=True)
        for artifact in artifacts:
            source = d / artifact
            if source.exists():
                shutil.copy2(source, td / artifact)
                copied += 1
        for source in sorted(d.glob("stage2_skill_facts_*.dl")):
            shutil.copy2(source, td / source.name)
            copied += 1

    print(f"Copied {copied} stage2 artifacts to {dst}")


if __name__ == "__main__":
    main()
