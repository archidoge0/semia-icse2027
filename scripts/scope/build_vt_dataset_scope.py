#!/usr/bin/env python3
"""Build the VirusTotal scope from the labeled VT CSV.

Input:
- resources/clawhub-virustotal-2026_02_26.csv

Output:
- scope/vt_dataset.scope

The scope is the sorted, deduplicated set of skill_ids appearing in the CSV
that also have a corresponding directory under resources/skills/skills/.
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CSV = REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv"
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_OUT = REPO_ROOT / "scope" / "vt_dataset.scope"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build VT-labeled scope from the VirusTotal CSV")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Input VT CSV path")
    parser.add_argument("--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR, help="Skills root directory")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output scope file path")
    args = parser.parse_args()

    selected: set[str] = set()
    skipped: list[str] = []
    with open(args.csv, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            skill_id = (row.get("skill_id") or "").strip()
            if not skill_id:
                continue
            owner, _, slug = skill_id.partition("/")
            if not owner or not slug:
                continue
            if (args.skills_dir / owner / slug).is_dir():
                selected.add(skill_id)
            else:
                skipped.append(skill_id)

    ordered = sorted(selected)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(ordered) + "\n", encoding="utf-8")
    print(f"Wrote {len(ordered)} skills -> {args.out}")
    if skipped:
        print(f"  skipped {len(skipped)} skill_ids without on-disk source (showing up to 5): {skipped[:5]}")


if __name__ == "__main__":
    main()
