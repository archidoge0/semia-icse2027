"""Copy only initial candidates and metadata for the single-pass ablation."""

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
    if not src.is_dir():
        raise FileNotFoundError(f"Missing Stage 2 run: {src}")
    if src.resolve() == dst.resolve():
        raise ValueError("Use a separate directory for single-pass outputs")
    dst.mkdir(parents=True, exist_ok=True)
    ids = Path(args.scope).read_text().splitlines() if args.scope else [args.skill]
    copied = 0
    for skill_id in ids:
        if not skill_id.strip():
            continue
        name = skill_id.strip().replace("/", "__")
        origin = src / name
        target = dst / name
        if target.is_symlink():
            raise ValueError(f"Refusing to overwrite a linked directory: {target}")
        target.mkdir(exist_ok=True)
        for stale in ("stage2_skill_facts.dl", "stage2_metadata.json", "stage3_labels.csv",
                      "stage3_metadata.json"):
            (target / stale).unlink(missing_ok=True)
        for old in target.glob("stage2_skill_facts_*.dl"):
            old.unlink()
        for filename in ("stage2_metadata.json", "stage2_skill_facts_0.dl"):
            source = origin / filename
            if source.is_file():
                shutil.copy2(source, target / filename)
                copied += 1

    print(f"Copied {copied} single-pass artifacts to {dst}")


if __name__ == "__main__":
    main()
