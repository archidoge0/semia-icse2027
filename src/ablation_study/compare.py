"""
Compare LLM-as-a-Judge ablation results with ground truth or Semia results.

This module computes precision, recall, FPR, FNR metrics for the ablation study.
"""

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from semia_audit.labels import MALICIOUS_LABELS


@dataclass
class ComparisonMetrics:
    """Metrics for comparing detection results."""
    # Overall metrics
    precision: float
    recall: float
    f1_score: float
    fpr: float  # False Positive Rate
    fnr: float  # False Negative Rate

    # Counts
    true_positives: int
    false_positives: int
    true_negatives: int
    false_negatives: int

    # Per-label metrics
    label_metrics: Dict[str, Dict[str, float]]

    def __str__(self) -> str:
        return (
            f"Precision: {self.precision:.1%}\n"
            f"Recall: {self.recall:.1%}\n"
            f"F1 Score: {self.f1_score:.2f}\n"
            f"FPR: {self.fpr:.1%}\n"
            f"FNR: {self.fnr:.1%}\n"
            f"TP: {self.true_positives}, FP: {self.false_positives}, "
            f"TN: {self.true_negatives}, FN: {self.false_negatives}"
        )


def load_ground_truth(ground_truth_path: Path) -> Dict[str, Set[str]]:
    """
    Load ground truth labels from a file.

    Expected format (CSV or JSON):
    - CSV: skill_id,label columns
    - JSON: {"skill_id": ["label1", "label2", ...], ...}

    Returns:
        Dict mapping skill_id to set of ground truth labels
    """
    ground_truth_path = Path(ground_truth_path)

    if ground_truth_path.suffix == ".json":
        with open(ground_truth_path, encoding="utf-8") as f:
            data = json.load(f)
            return {k: set(v) for k, v in data.items()}

    elif ground_truth_path.suffix == ".csv":
        result = {}
        with open(ground_truth_path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                skill_id = row["skill_id"]
                label = row["label"]
                if skill_id not in result:
                    result[skill_id] = set()
                result[skill_id].add(label)
        return result

    else:
        raise ValueError(f"Unknown ground truth format: {ground_truth_path.suffix}")


def load_predictions(predictions_path: Path) -> Dict[str, Set[str]]:
    """
    Load predictions from ablation study output.

    Args:
        predictions_path: Path to CSV file with predictions

    Returns:
        Dict mapping skill_id to set of predicted labels
    """
    predictions_path = Path(predictions_path)

    result = {}

    if predictions_path.suffix == ".json":
        with open(predictions_path, encoding="utf-8") as f:
            data = json.load(f)
            # Handle ablation summary format
            if "results" in data:
                for item in data["results"]:
                    skill_id = item["skill_id"]
                    labels = set(item.get("detected_labels", []))
                    result[skill_id] = labels
            else:
                return {k: set(v) for k, v in data.items()}

    elif predictions_path.suffix == ".csv":
        with open(predictions_path, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                skill_id = row["skill_id"]
                label = row["label"]
                if skill_id not in result:
                    result[skill_id] = set()
                result[skill_id].add(label)

    return result


def compute_metrics(
    ground_truth: Dict[str, Set[str]],
    predictions: Dict[str, Set[str]],
    labels: Optional[List[str]] = None,
) -> ComparisonMetrics:
    """
    Compute comparison metrics between ground truth and predictions.

    Args:
        ground_truth: Dict mapping skill_id to ground truth labels
        predictions: Dict mapping skill_id to predicted labels
        labels: List of labels to consider (default: MALICIOUS_LABELS)

    Returns:
        ComparisonMetrics with precision, recall, FPR, FNR, etc.
    """
    if labels is None:
        labels = MALICIOUS_LABELS

    labels_set = set(labels)

    # Aggregate counts
    tp = 0  # True Positives
    fp = 0  # False Positives
    tn = 0  # True Negatives
    fn = 0  # False Negatives

    # Per-label counts
    label_tp = {label: 0 for label in labels}
    label_fp = {label: 0 for label in labels}
    label_tn = {label: 0 for label in labels}
    label_fn = {label: 0 for label in labels}

    # Get all skill IDs
    all_skills = set(ground_truth.keys()) | set(predictions.keys())

    for skill_id in all_skills:
        gt_labels = ground_truth.get(skill_id, set()) & labels_set
        pred_labels = predictions.get(skill_id, set()) & labels_set

        for label in labels:
            is_positive_gt = label in gt_labels
            is_positive_pred = label in pred_labels

            if is_positive_gt and is_positive_pred:
                tp += 1
                label_tp[label] += 1
            elif not is_positive_gt and is_positive_pred:
                fp += 1
                label_fp[label] += 1
            elif is_positive_gt and not is_positive_pred:
                fn += 1
                label_fn[label] += 1
            else:  # not is_positive_gt and not is_positive_pred
                tn += 1
                label_tn[label] += 1

    # Compute overall metrics
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1_score = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0.0

    # Compute per-label metrics
    label_metrics = {}
    for label in labels:
        l_tp, l_fp, l_tn, l_fn = label_tp[label], label_fp[label], label_tn[label], label_fn[label]
        l_precision = l_tp / (l_tp + l_fp) if (l_tp + l_fp) > 0 else 0.0
        l_recall = l_tp / (l_tp + l_fn) if (l_tp + l_fn) > 0 else 0.0
        l_f1 = 2 * l_precision * l_recall / (l_precision + l_recall) if (l_precision + l_recall) > 0 else 0.0
        l_fpr = l_fp / (l_fp + l_tn) if (l_fp + l_tn) > 0 else 0.0
        l_fnr = l_fn / (l_fn + l_tp) if (l_fn + l_tp) > 0 else 0.0

        label_metrics[label] = {
            "precision": l_precision,
            "recall": l_recall,
            "f1_score": l_f1,
            "fpr": l_fpr,
            "fnr": l_fnr,
            "tp": l_tp,
            "fp": l_fp,
            "tn": l_tn,
            "fn": l_fn,
        }

    return ComparisonMetrics(
        precision=precision,
        recall=recall,
        f1_score=f1_score,
        fpr=fpr,
        fnr=fnr,
        true_positives=tp,
        false_positives=fp,
        true_negatives=tn,
        false_negatives=fn,
        label_metrics=label_metrics,
    )


def compare_ablation_with_semia(
    ablation_results_path: Path,
    semia_results_path: Path,
    ground_truth_path: Optional[Path] = None,
) -> Tuple[ComparisonMetrics, ComparisonMetrics]:
    """
    Compare ablation study results with Semia results.

    Args:
        ablation_results_path: Path to ablation study CSV output
        semia_results_path: Path to Semia stage3 CSV output
        ground_truth_path: Optional path to ground truth labels

    Returns:
        Tuple of (ablation_metrics, semia_metrics)
    """
    ablation_preds = load_predictions(ablation_results_path)
    semia_preds = load_predictions(semia_results_path)

    if ground_truth_path:
        ground_truth = load_ground_truth(ground_truth_path)
    else:
        # Use Semia results as pseudo ground truth if no GT provided
        print("[!] Warning: No ground truth provided, using Semia results as reference")
        ground_truth = semia_preds

    ablation_metrics = compute_metrics(ground_truth, ablation_preds)
    semia_metrics = compute_metrics(ground_truth, semia_preds)

    return ablation_metrics, semia_metrics


def print_comparison_table(
    ablation_metrics: ComparisonMetrics,
    semia_metrics: ComparisonMetrics,
) -> str:
    """Generate a comparison table as formatted string."""
    lines = [
        "=" * 60,
        "ABLATION STUDY: LLM-as-Judge vs Semia Comparison",
        "=" * 60,
        "",
        f"{'Metric':<20} {'LLM-as-Judge':>15} {'Semia':>15}",
        "-" * 60,
        f"{'Precision':<20} {ablation_metrics.precision:>14.1%} {semia_metrics.precision:>14.1%}",
        f"{'Recall':<20} {ablation_metrics.recall:>14.1%} {semia_metrics.recall:>14.1%}",
        f"{'F1 Score':<20} {ablation_metrics.f1_score:>14.2f} {semia_metrics.f1_score:>14.2f}",
        f"{'FPR':<20} {ablation_metrics.fpr:>14.1%} {semia_metrics.fpr:>14.1%}",
        f"{'FNR':<20} {ablation_metrics.fnr:>14.1%} {semia_metrics.fnr:>14.1%}",
        "-" * 60,
        f"{'True Positives':<20} {ablation_metrics.true_positives:>15} {semia_metrics.true_positives:>15}",
        f"{'False Positives':<20} {ablation_metrics.false_positives:>15} {semia_metrics.false_positives:>15}",
        f"{'True Negatives':<20} {ablation_metrics.true_negatives:>15} {semia_metrics.true_negatives:>15}",
        f"{'False Negatives':<20} {ablation_metrics.false_negatives:>15} {semia_metrics.false_negatives:>15}",
        "=" * 60,
        "",
        "Per-Label Comparison (Recall):",
        "-" * 60,
    ]

    for label in MALICIOUS_LABELS:
        abl_recall = ablation_metrics.label_metrics.get(label, {}).get("recall", 0)
        sem_recall = semia_metrics.label_metrics.get(label, {}).get("recall", 0)
        short_label = label[:35] + "..." if len(label) > 35 else label
        lines.append(f"{short_label:<38} {abl_recall:>8.1%} {sem_recall:>8.1%}")

    lines.append("=" * 60)

    return "\n".join(lines)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Compare ablation study results with Semia")
    parser.add_argument("--ablation", type=Path, required=True, help="Ablation results CSV")
    parser.add_argument("--semia", type=Path, required=True, help="Semia stage3 results CSV")
    parser.add_argument("--ground-truth", type=Path, help="Ground truth labels (optional)")
    parser.add_argument("--output", type=Path, help="Output file for comparison report")

    args = parser.parse_args()

    ablation_metrics, semia_metrics = compare_ablation_with_semia(
        args.ablation,
        args.semia,
        args.ground_truth,
    )

    report = print_comparison_table(ablation_metrics, semia_metrics)
    print(report)

    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"\n[*] Report saved to: {args.output}")


if __name__ == "__main__":
    main()
