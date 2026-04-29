#!/usr/bin/env python3
"""Compute corpus-level dataset statistics for the eval section.

Emits:
- total_skills_collected (from scope/all_skills.scope)
- vt_dataset_size (from scope/vt_dataset.scope; skills with completed VT scan)
- stratified_sample_size (from scope/vt_stratified_sample.scope)
- gt_positive / gt_clean (from final_labels in vt_stratified_sample_resolved.csv)
- clawhub_coverage (scanned-by-ClawHub subset within the sample, from
  output/vt_stratified_sample_comparison.csv)
- clawhub_gt_positive / clawhub_gt_clean (within the covered subset)

Usage:
    uv run python scripts/aggregate/agg_corpus_stats.py
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ALL_SKILLS_SCOPE = REPO_ROOT / "scope" / "all_skills.scope"
VT_DATASET_SCOPE = REPO_ROOT / "scope" / "vt_dataset.scope"
SAMPLE_SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"
RESOLVED_CSV = REPO_ROOT / "resources" / "sample_data" / "vt_stratified_sample_resolved.csv"
COMPARISON_CSV = REPO_ROOT / "output" / "vt_stratified_sample_comparison.csv"
OUTPUT = REPO_ROOT / "output" / "corpus_stats.json"


def count_scope(path: Path) -> int:
    if not path.exists():
        return 0
    return sum(1 for line in path.read_text().splitlines() if line.strip())


def main() -> None:
    total_skills = count_scope(ALL_SKILLS_SCOPE)
    vt_dataset = count_scope(VT_DATASET_SCOPE)
    sample = count_scope(SAMPLE_SCOPE)

    with RESOLVED_CSV.open(newline="") as f:
        resolved = list(csv.DictReader(f))

    def is_gt_positive(r: dict[str, str]) -> bool:
        # Resolution semantics (mirrors agg_comparison.load_resolved_ground_truth):
        #   final_labels = ""      -> Semia was correct; GT = semia_labels (positive iff non-empty)
        #   final_labels = "N.A."  -> GT-clean
        #   otherwise              -> GT = final_labels (positive)
        final = r.get("final_labels", "").strip()
        if final.upper() == "N.A.":
            return False
        if final:
            return True
        return r.get("semia_labels", "").strip() != ""

    gt_positive = sum(1 for r in resolved if is_gt_positive(r))
    gt_clean = len(resolved) - gt_positive
    pos_rate = gt_positive / len(resolved) if resolved else 0.0

    clawhub_covered = clawhub_pos = clawhub_clean = 0
    if COMPARISON_CSV.exists():
        with COMPARISON_CSV.open(newline="") as f:
            matrix = {r["skill_id"]: r for r in csv.DictReader(f)}
        for r in resolved:
            m = matrix.get(r["skill_id"])
            if m is None or m.get("clawhub_scanned", "").strip() != "1":
                continue
            clawhub_covered += 1
            if is_gt_positive(r):
                clawhub_pos += 1
            else:
                clawhub_clean += 1

    stats = {
        "total_skills_collected": total_skills,
        "vt_dataset_size": vt_dataset,
        "stratified_sample_size": sample,
        "gt_positive_skills": gt_positive,
        "gt_clean_skills": gt_clean,
        "gt_positive_rate": round(pos_rate, 4),
        "clawhub_covered_skills": clawhub_covered,
        "clawhub_uncovered_skills": sample - clawhub_covered,
        "clawhub_gt_positive": clawhub_pos,
        "clawhub_gt_clean": clawhub_clean,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(stats, indent=2) + "\n")

    print("Corpus statistics:")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    print(f"\nWritten to {OUTPUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
