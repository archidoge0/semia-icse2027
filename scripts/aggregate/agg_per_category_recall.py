"""Join adjudicated labels to fresh predictions by skill ID for per-category recall."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from semia_audit.benchmark import adjudicated, label_set, scoped_rows

REPO_ROOT = Path(__file__).resolve().parents[2]
MATRIX = REPO_ROOT / "output/vt_stratified_sample_comparison.csv"
DEFAULT_OUTPUT = REPO_ROOT / "output" / "per_category_recall.csv"

# Category code -> taxonomy label name (must match resources/*_labels.txt)
CATEGORY_ORDER = [
    ("MHG", "ungated_irreversible_operation"),
    ("SC", "shadow_credentials"),
    ("SLRO", "sensitive_local_resource_overreach"),
    ("DEP", "dangerous_execution_primitives"),
    ("UDS", "unverifiable_dependency_source"),
    ("UCI", "unsanitized_context_ingestion"),
    ("IEC", "implicit_egress_channels"),
    ("BCC", "behavior_claim_contradiction"),
    ("OBF", "obfuscation"),
    ("HCC", "hardcoded_c2_communication"),
    ("DMP", "dormant_malicious_payload"),
]


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--gt-column", default="final_labels", choices=["final_labels", "labels_A", "labels_B"])
    p.add_argument("--matrix", type=Path, default=MATRIX)
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = p.parse_args()
    rows = adjudicated("vt_stratified_sample")
    matrix = scoped_rows(args.matrix, list(rows))
    pairs = [(label_set(row[args.gt_column]), label_set(matrix[sid]["semia_labels"] or "NONE"))
             for sid, row in rows.items()]

    counts = []
    total_gt = total_det = 0
    for code, label in CATEGORY_ORDER:
        gt = det = 0
        for gt_set, pred_set in pairs:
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

    print(f"Per-category recall (GT={args.gt_column}, Pred=semia_labels):")
    print(f"  {'Cat':<6} {'#GT':>5} {'#Det':>5}  Recall")
    for code, _, gt, det, rcl in counts:
        rcl_str = f"{rcl*100:.1f}%" if gt else "  N/A"
        print(f"  {code:<6} {gt:>5} {det:>5}  {rcl_str}")
    print(f"  {'Total':<6} {total_gt:>5} {total_det:>5}  {total_det/total_gt*100:.1f}%")
    print(f"\nWritten to {args.output}")


if __name__ == "__main__":
    main()
