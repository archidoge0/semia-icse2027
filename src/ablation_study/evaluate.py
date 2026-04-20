#!/usr/bin/env python3
"""Evaluate ablation study results against ground truth (human labels from GitHub issues).

Usage:
    python -m ablation_study.evaluate \
        --scope /path/to/scope/dev_dataset.scope \
        --ablation-dir /path/to/ablation_llm \
        --output /path/to/output/ablation_comparison.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Dict, Set, List

REPO_ROOT = Path(__file__).resolve().parents[2]

# Ground truth scope files
MALICIOUS_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
SAFE_SCOPE = REPO_ROOT / "scope" / "human_audit_safe.scope"

# Hard labels (same as agg_comparison.py)
HARD_LABELS = frozenset({
    "shadow_credentials",
    "sensitive_local_resource_overreach",
    "dangerous_execution_primitives",
    "unverifiable_dependency_source",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "obfuscation",
    "hardcoded_c2_communication",
    "dormant_malicious_payload",
})


def load_scope(scope_file: Path) -> List[str]:
    """Load skill IDs from scope file."""
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def load_ground_truth_from_scopes(
    malicious_scope: Path = MALICIOUS_SCOPE,
    safe_scope: Path = SAFE_SCOPE,
) -> Set[str]:
    """Load ground truth positive skill IDs from scope files.

    Returns:
        Set of skill_ids that are malicious (ground truth positive)
    """
    malicious_ids = set()
    if malicious_scope.exists():
        malicious_ids = set(load_scope(malicious_scope))
    else:
        print(f"Warning: {malicious_scope} not found")

    # Optionally verify safe scope exists
    if safe_scope.exists():
        safe_ids = set(load_scope(safe_scope))
        # Check for overlap (shouldn't happen)
        overlap = malicious_ids & safe_ids
        if overlap:
            print(f"Warning: {len(overlap)} skills in both malicious and safe scopes")

    return malicious_ids


def _has_hard(labels: Set[str]) -> bool:
    """Check if any hard label is present."""
    return bool(labels & HARD_LABELS)


def load_ablation_labels(ablation_dir: Path) -> Dict[str, Set[str]]:
    """Load ablation study labels from output directory.

    Expects structure: ablation_dir/<skill_folder>/ablation_judgment.json
    """
    result: Dict[str, Set[str]] = {}
    if not ablation_dir.exists():
        print(f"Warning: {ablation_dir} not found")
        return result

    for skill_dir in sorted(ablation_dir.iterdir()):
        if not skill_dir.is_dir():
            continue

        # Convert folder name to skill_id: "owner__slug" -> "owner/slug"
        folder_name = skill_dir.name
        if "__" in folder_name:
            owner, slug = folder_name.split("__", 1)
            sid = f"{owner}/{slug}"
        else:
            sid = folder_name

        # Read JSON
        judgment_json = skill_dir / "ablation_judgment.json"
        if judgment_json.exists():
            data = json.loads(judgment_json.read_text(encoding="utf-8"))
            for lb in data.get("detected_labels", []):
                if lb in HARD_LABELS:
                    result.setdefault(sid, set()).add(lb)

    return result


def load_semia_labels(stage3_dir: Path) -> Dict[str, Set[str]]:
    """Load Semia Stage3 labels for comparison."""
    result: Dict[str, Set[str]] = {}
    if not stage3_dir.exists():
        return result
    for skill_dir in sorted(stage3_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        labels_csv = skill_dir / "stage3_labels.csv"
        if not labels_csv.exists():
            continue
        folder_name = skill_dir.name
        if "__" in folder_name:
            owner, slug = folder_name.split("__", 1)
            sid = f"{owner}/{slug}"
        else:
            sid = folder_name
        with open(labels_csv, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                lb = row.get("label", "").strip()
                if lb in HARD_LABELS:
                    result.setdefault(sid, set()).add(lb)
    return result


def _safe_div(num: float, den: float) -> float:
    return num / den if den else 0.0


def _f1(tp: int, fp: int, fn: int) -> float:
    prec = _safe_div(tp, tp + fp)
    rec = _safe_div(tp, tp + fn)
    return _safe_div(2 * prec * rec, prec + rec)


def compute_metrics(
    skill_ids: List[str],
    gt_positive_ids: Set[str],
    pred: Dict[str, Set[str]],
    name: str,
) -> Dict[str, str]:
    """Compute TP, FP, FN, Precision, Recall, F1 for a predictor.

    Args:
        skill_ids: List of skill IDs to evaluate
        gt_positive_ids: Set of skill IDs that are ground truth positive (malicious)
        pred: Dict mapping skill_id to set of predicted labels
        name: Name of the system being evaluated
    """
    gt_pos = gt_positive_ids & set(skill_ids)
    pred_pos = {sid for sid in skill_ids if _has_hard(pred.get(sid, set()))}

    tp = len(gt_pos & pred_pos)
    fn = len(gt_pos - pred_pos)
    fp = len(pred_pos - gt_pos)
    tn = len(set(skill_ids) - gt_pos - pred_pos)

    precision = _safe_div(tp, tp + fp)
    recall = _safe_div(tp, tp + fn)
    f1 = _f1(tp, fp, fn)
    fpr = _safe_div(fp, fp + tn)
    fnr = _safe_div(fn, fn + tp)

    return {
        "system": name,
        "scope_skills": str(len(skill_ids)),
        "gt_positives": str(len(gt_pos)),
        "pred_positives": str(len(pred_pos)),
        "tp": str(tp),
        "fn": str(fn),
        "fp": str(fp),
        "tn": str(tn),
        "precision": f"{precision:.4f}",
        "recall": f"{recall:.4f}",
        "f1": f"{f1:.4f}",
        "fpr": f"{fpr:.4f}",
        "fnr": f"{fnr:.4f}",
    }


def print_comparison(metrics_list: List[Dict[str, str]]) -> None:
    """Print comparison table."""
    print()
    print("=" * 100)
    print("  Ablation Study Comparison (skill-level binary, hard labels only)")
    print("=" * 100)
    print()

    headers = ["system", "skills", "GT+", "Pred+", "TP", "FN", "FP", "Precision", "Recall", "F1", "FPR", "FNR"]
    print(f"  {headers[0]:<12} " + " ".join(f"{h:>8}" for h in headers[1:]))
    print(f"  {'─'*12} " + " ".join(f"{'─'*8}" for _ in headers[1:]))

    for m in metrics_list:
        print(
            f"  {m['system']:<12} "
            f"{m['scope_skills']:>8} "
            f"{m['gt_positives']:>8} "
            f"{m['pred_positives']:>8} "
            f"{m['tp']:>8} "
            f"{m['fn']:>8} "
            f"{m['fp']:>8} "
            f"{float(m['precision'])*100:>7.1f}% "
            f"{float(m['recall'])*100:>7.1f}% "
            f"{float(m['f1'])*100:>7.1f}% "
            f"{float(m['fpr'])*100:>7.1f}% "
            f"{float(m['fnr'])*100:>7.1f}%"
        )
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate ablation study results against ground truth"
    )
    parser.add_argument(
        "--scope", type=Path, required=True,
        help="Path to scope file (e.g., scope/dev_dataset.scope)"
    )
    parser.add_argument(
        "--ablation-dir", type=Path, required=True,
        help="Path to ablation study output directory"
    )
    parser.add_argument(
        "--semia-dir", type=Path, default=None,
        help="Path to Semia stage3 output directory (optional, for comparison)"
    )
    parser.add_argument(
        "--pipeline-dir", type=Path, default=None,
        help="Path to alternative pipeline stage3 output directory (e.g., GPT-5.3 pipeline ablation)"
    )
    parser.add_argument(
        "--malicious-scope", type=Path, default=MALICIOUS_SCOPE,
        help="Path to malicious scope file (ground truth positive)"
    )
    parser.add_argument(
        "--safe-scope", type=Path, default=SAFE_SCOPE,
        help="Path to safe scope file (ground truth negative)"
    )
    parser.add_argument(
        "--output", type=Path, default=None,
        help="Output CSV path for comparison results"
    )

    args = parser.parse_args()

    # Load scope
    scope_file = REPO_ROOT / args.scope if not args.scope.is_absolute() else args.scope
    skill_ids = load_scope(scope_file)
    print(f"Scope: {len(skill_ids)} skills from {scope_file.name}")

    # Load ground truth from scope files
    malicious_scope = REPO_ROOT / args.malicious_scope if not args.malicious_scope.is_absolute() else args.malicious_scope
    safe_scope = REPO_ROOT / args.safe_scope if not args.safe_scope.is_absolute() else args.safe_scope
    gt_positive_ids = load_ground_truth_from_scopes(malicious_scope, safe_scope)
    gt_pos_in_scope = gt_positive_ids & set(skill_ids)
    print(f"Ground truth: {len(gt_pos_in_scope)} malicious, {len(skill_ids) - len(gt_pos_in_scope)} safe")

    # Load ablation results
    ablation = load_ablation_labels(args.ablation_dir)
    ablation = {k: v for k, v in ablation.items() if k in set(skill_ids)}
    abl_pos = sum(1 for sid in skill_ids if _has_hard(ablation.get(sid, set())))
    print(f"Ablation: {abl_pos} positive predictions")

    metrics_list = []

    # Ablation metrics
    abl_metrics = compute_metrics(skill_ids, gt_positive_ids, ablation, "ablation")
    metrics_list.append(abl_metrics)

    # Semia metrics (if provided)
    if args.semia_dir:
        semia_dir = REPO_ROOT / args.semia_dir if not args.semia_dir.is_absolute() else args.semia_dir
        semia = load_semia_labels(semia_dir)
        semia = {k: v for k, v in semia.items() if k in set(skill_ids)}
        sm_pos = sum(1 for sid in skill_ids if _has_hard(semia.get(sid, set())))
        print(f"Semia: {sm_pos} positive predictions")

        sm_metrics = compute_metrics(skill_ids, gt_positive_ids, semia, "semia")
        metrics_list.append(sm_metrics)

    # Pipeline ablation metrics (if provided)
    if args.pipeline_dir:
        pipeline_dir = REPO_ROOT / args.pipeline_dir if not args.pipeline_dir.is_absolute() else args.pipeline_dir
        pipeline = load_semia_labels(pipeline_dir)
        pipeline = {k: v for k, v in pipeline.items() if k in set(skill_ids)}
        pl_pos = sum(1 for sid in skill_ids if _has_hard(pipeline.get(sid, set())))
        print(f"Pipeline ablation: {pl_pos} positive predictions")

        pl_metrics = compute_metrics(skill_ids, gt_positive_ids, pipeline, "pipeline")
        metrics_list.append(pl_metrics)

    # Print comparison
    print_comparison(metrics_list)

    # Write output CSV
    if args.output:
        output_path = REPO_ROOT / args.output if not args.output.is_absolute() else args.output
        output_path.parent.mkdir(parents=True, exist_ok=True)

        cols = ["system", "scope_skills", "gt_positives", "pred_positives",
                "tp", "fn", "fp", "tn", "precision", "recall", "f1", "fpr", "fnr"]
        with open(output_path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=cols)
            writer.writeheader()
            writer.writerows(metrics_list)
        print(f"Results written to: {output_path}")


if __name__ == "__main__":
    main()
