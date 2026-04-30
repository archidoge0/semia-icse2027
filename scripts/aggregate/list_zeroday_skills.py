#!/usr/bin/env python3
"""Emit the semantic-vulnerable skill list (zero-day candidate pool).

Filter (all must hold on a row of vt_stratified_sample_resolved.csv):
- vt        == 0   (VirusTotal did not flag)
- github    == 0   (ClawHub /scan did not flag)
- semia     == 1   (Semia flagged it)
- final_labels non-empty AND != "N.A." (human reviewers confirmed at least one label)

These are skills with semantic vulnerabilities that signature-based
scanners missed; the actual zero-days (skills with concrete real-world
harm) are filtered from this pool by manual review.

Output is written to output/zeroday/semantic_vulnerable_skills.csv (gitignored)
and a plain skill_id list to output/zeroday/semantic_vulnerable_skills.txt.

Usage:
    uv run python scripts/aggregate/list_zeroday_skills.py
    uv run python scripts/aggregate/list_zeroday_skills.py --input <csv> --output-dir <dir>
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = REPO_ROOT / "resources" / "sample_data" / "vt_stratified_sample_resolved.csv"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "output" / "zeroday"

OUT_FIELDNAMES = [
    "skill_id",
    "github",
    "vt",
    "semia",
    "semia_labels",
    "a_labels",
    "b_labels",
    "final_labels",
]


def is_zeroday(row: dict[str, str]) -> bool:
    final = row.get("final_labels", "").strip()
    return (
        row.get("vt", "").strip() == "0"
        and row.get("github", "").strip() == "0"
        and row.get("semia", "").strip() == "1"
        and final != ""
        and final.upper() != "N.A."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    with args.input.open(newline="") as f:
        rows = [r for r in csv.DictReader(f) if is_zeroday(r)]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "semantic_vulnerable_skills.csv"
    txt_path = args.output_dir / "semantic_vulnerable_skills.txt"

    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUT_FIELDNAMES, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    with txt_path.open("w") as f:
        for r in rows:
            f.write(r["skill_id"] + "\n")

    print(f"matched: {len(rows)} skills")
    print(f"  csv: {csv_path.relative_to(REPO_ROOT)}")
    print(f"  txt: {txt_path.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
