#!/usr/bin/env python3
"""Per-category detection recall on the labeled sample.

For each label category, count:
- #GT (instances appearing in the ground-truth column)
- #Detected (instances where the GT label is also present in semia_labels)
- recall = detected / GT

Ground-truth source defaults to `final_labels` (post-adjudication). Other
sources can be selected via --gt-column to mirror alternative interpretations
(e.g. `a_labels` or `b_labels`); the eval.tex per-category table appears to
use a near-`a_labels` snapshot, so this flag is provided for cross-check.

Usage:
    uv run python scripts/aggregate/agg_per_category_recall.py
    uv run python scripts/aggregate/agg_per_category_recall.py --gt-column a_labels
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RESOLVED_CSV = REPO_ROOT / "resources" / "sample_data" / "vt_stratified_sample_resolved.csv"
DEFAULT_OUTPUT = REPO_ROOT / "output" / "per_category_recall.csv"

# Category code -> taxonomy label name (must match resources/*_labels.txt)
CATEGORY_ORDER = [
    ("MHG", "ungated_irreversible_operation"),
    ("HPSC", "shadow_credentials"),
    ("SLRO", "sensitive_local_resource_overreach"),
    ("DEP", "dangerous_execution_primitives"),
    ("UMA", "unverifiable_dependency_source"),
    ("UCI", "unsanitized_context_ingestion"),
    ("IEC", "implicit_egress_channels"),
    ("BCC", "behavior_claim_contradiction"),
    ("OBF", "obfuscation"),
    ("HCC", "hardcoded_c2_communication"),
    ("DMP", "dormant_malicious_payload"),
]


def split(s: str) -> set[str]:
    return {t for t in (s or "").split(";") if t and t.strip().upper() != "N.A."}


def resolved_gt_labels(row: dict[str, str]) -> set[str]:
    """Effective GT label set per the resolution semantics in agg_comparison.

    final_labels = ""      -> Semia was correct, use semia_labels
    final_labels = "N.A."  -> empty (GT-clean)
    otherwise              -> use final_labels
    """
    final = row.get("final_labels", "").strip()
    if final.upper() == "N.A.":
        return set()
    if final:
        return split(final)
    return split(row.get("semia_labels", ""))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--gt-column", default="resolved",
                   choices=["resolved", "final_labels", "a_labels", "b_labels", "semia_labels"],
                   help="'resolved' applies the final_labels-fallback-to-semia rule")
    p.add_argument("--pred-column", default="semia_labels")
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = p.parse_args()

    with RESOLVED_CSV.open(newline="") as f:
        rows = list(csv.DictReader(f))

    counts = []
    total_gt = total_det = 0
    for code, label in CATEGORY_ORDER:
        gt = det = 0
        for r in rows:
            gt_set = resolved_gt_labels(r) if args.gt_column == "resolved" else split(r.get(args.gt_column, ""))
            pred_set = split(r.get(args.pred_column, ""))
            if label in gt_set:
                gt += 1
                if label in pred_set:
                    det += 1
        recall = det / gt if gt else float("nan")
        counts.append((code, label, gt, det, recall))
        total_gt += gt
        total_det += det

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["category", "label", "gt_instances", "detected", "recall"])
        for code, label, gt, det, r in counts:
            w.writerow([code, label, gt, det, f"{r:.4f}" if gt else ""])
        total_recall = total_det / total_gt if total_gt else 0.0
        w.writerow(["Total", "", total_gt, total_det, f"{total_recall:.4f}"])

    print(f"Per-category recall (GT={args.gt_column}, Pred={args.pred_column}):")
    print(f"  {'Cat':<6} {'#GT':>5} {'#Det':>5}  Recall")
    for code, _, gt, det, rcl in counts:
        rcl_str = f"{rcl*100:.1f}%" if gt else "  N/A"
        print(f"  {code:<6} {gt:>5} {det:>5}  {rcl_str}")
    print(f"  {'Total':<6} {total_gt:>5} {total_det:>5}  {total_det/total_gt*100:.1f}%")
    print(f"\nWritten to {args.output.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
