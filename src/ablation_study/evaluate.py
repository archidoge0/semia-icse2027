#!/usr/bin/env python3
"""Evaluate ablation study results against ground truth (human labels from GitHub issues).

Usage:
    python -m ablation_study.evaluate \
        --scope /path/to/scope/dev_dataset.scope \
        --pipeline-dir /path/to/ablation_pipeline \
        --output /path/to/output/ablation_comparison.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Dict, Set, List

from ablation_study.judge import validate_judgments
from semia_audit.benchmark import SAMPLES, adjudicated, label_set
from semia_audit.labels import ALL_LABELS, MALICIOUS_LABELS

REPO_ROOT = Path(__file__).resolve().parents[2]

DEFAULT_GROUND_TRUTH = REPO_ROOT / "scope" / "github_issues.scope"
DEFAULT_VT_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
GT_LABEL_SEPARATOR = ";"
# Legacy compatibility export used by a few tests/importers. Runtime filtering
# is dataset-specific via ``compare_labels_for`` below.
COMPARE_LABELS = frozenset(ALL_LABELS)

_DEV_DATASETS = frozenset({"dev_dataset", "dev_mini_dataset"})


def compare_labels_for(dataset_name: str) -> frozenset[str]:
    if dataset_name in _DEV_DATASETS:
        return frozenset(MALICIOUS_LABELS)
    return frozenset(ALL_LABELS)


def load_scope(scope_file: Path) -> List[str]:
    """Load skill IDs from scope file."""
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def load_ground_truth(ground_truth_scope: Path = DEFAULT_GROUND_TRUTH) -> Set[str]:
    """Load ground truth positive skill IDs from a scope file."""
    if ground_truth_scope.exists():
        return set(load_scope(ground_truth_scope))
    print(f"Warning: {ground_truth_scope} not found")
    return set()


def load_ground_truth_label_map(
    ground_truth_csv: Path,
    label_column: str,
    compare_labels: frozenset[str],
) -> Dict[str, Set[str]]:
    """Read explicit labels only. A prediction cannot supply a missing label."""
    with open(ground_truth_csv, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = reader.fieldnames or []
        if "skill_id" not in fieldnames:
            raise ValueError(f"{ground_truth_csv} missing required 'skill_id' column")
        if label_column not in fieldnames:
            raise ValueError(f"{ground_truth_csv} missing required '{label_column}' column")

        result: Dict[str, Set[str]] = {}
        for row in reader:
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue

            raw = row.get(label_column, "").strip()

            labels = {
                label.strip()
                for label in raw.split(GT_LABEL_SEPARATOR)
                if label.strip()
            } & compare_labels
            if labels:
                result[sid] = labels

    return result


def load_ground_truth_csv(
    ground_truth_csv: Path,
    label_column: str,
    compare_labels: frozenset[str],
) -> Set[str]:
    """Load positive ground-truth skill IDs from a CSV label column."""
    return set(load_ground_truth_label_map(
        ground_truth_csv, label_column, compare_labels,
    ))


def load_vt_labels(vt_csv: Path = DEFAULT_VT_CSV) -> tuple[Set[str], Set[str]]:
    """Return (positive_sids, scanned_sids) from benchmark VT CSV."""
    if not vt_csv.exists():
        print(f"Warning: {vt_csv} not found")
        return set(), set()

    positive: Set[str] = set()
    scanned: Set[str] = set()
    with open(vt_csv, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            scanned.add(sid)
            if row.get("is_malicious", "").strip().lower() == "true":
                positive.add(sid)

    return positive, scanned


def _labels_str(labels: Set[str]) -> str:
    return GT_LABEL_SEPARATOR.join(sorted(labels))


def _has_detection(labels: Set[str], compare_labels: frozenset[str]) -> bool:
    """Check if any comparison label is present."""
    return bool(labels & compare_labels)


def load_pipeline_labels(
    pipeline_dir: Path,
    compare_labels: frozenset[str],
    scope: set[str] | None = None,
) -> Dict[str, Set[str]]:
    """Load pipeline ablation labels from output directory.

    Expects structure: pipeline_dir/<skill_folder>/ablation_judgment.json
    """
    result: Dict[str, Set[str]] = {}
    if not any(pipeline_dir.glob("*/ablation_judgment.json")):
        raise FileNotFoundError(f"No ablation judgments under {pipeline_dir}")

    for skill_dir in sorted(pipeline_dir.iterdir()):
        if not skill_dir.is_dir():
            continue

        # Convert folder name to skill_id: "owner__slug" -> "owner/slug"
        folder_name = skill_dir.name
        if "__" in folder_name:
            owner, slug = folder_name.split("__", 1)
            sid = f"{owner}/{slug}"
        else:
            sid = folder_name

        if scope is not None and sid not in scope:
            continue
        judgment_json = skill_dir / "ablation_judgment.json"
        if judgment_json.exists():
            data = json.loads(judgment_json.read_text(encoding="utf-8"))
            if data.get("error"):
                raise ValueError(f"{sid}: failed direct judgment: {data['error']}")
            if data.get("skill_id") not in (folder_name, sid):
                raise ValueError(f"{sid}: mismatched judgment ID")
            items = data["judgments"]
            indexed = {item["label"]: item for item in items}
            if len(items) != len(indexed):
                raise ValueError(f"{sid}: duplicate category judgments")
            decisions = validate_judgments(indexed)
            result[sid] = {j.label for j in decisions if j.detected and j.label in compare_labels}

    return result


def load_stage3_labels(
    stage3_dir: Path,
    compare_labels: frozenset[str],
) -> Dict[str, Set[str]]:
    """Load Stage 3 labels for comparison."""
    result: Dict[str, Set[str]] = {}
    if not any(stage3_dir.glob("*/stage3_labels.csv")):
        raise FileNotFoundError(f"No Stage 3 results under {stage3_dir}")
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
                if lb in compare_labels:
                    result.setdefault(sid, set()).add(lb)
    return result


def load_semia_labels(
    stage3_dir: Path,
    compare_labels: frozenset[str],
) -> Dict[str, Set[str]]:
    """Backward-compatible alias for Stage 3 label loading."""
    return load_stage3_labels(stage3_dir, compare_labels)


def _safe_div(num: float, den: float) -> float:
    return num / den if den else 0.0


def _f1(tp: int, fp: int, fn: int) -> float:
    prec = _safe_div(tp, tp + fp)
    rec = _safe_div(tp, tp + fn)
    return _safe_div(2 * prec * rec, prec + rec)


def compute_positive_metrics(
    skill_ids: List[str],
    gt_positive_ids: Set[str],
    pred_positive_ids: Set[str],
    name: str,
) -> Dict[str, str]:
    """Compute TP, FP, FN, Precision, Recall, F1 for binary predictions."""
    scope_set = set(skill_ids)
    gt_pos = gt_positive_ids & scope_set
    pred_pos = pred_positive_ids & scope_set

    tp = len(gt_pos & pred_pos)
    fn = len(gt_pos - pred_pos)
    fp = len(pred_pos - gt_pos)
    tn = len(scope_set - gt_pos - pred_pos)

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


def compute_label_metrics(
    skill_ids: List[str],
    gt_label_map: Dict[str, Set[str]],
    pred: Dict[str, Set[str]],
    name: str,
    compare_labels: frozenset[str],
) -> Dict[str, str]:
    """Compute label-level TP/FP/FN/TN over all skill/label pairs in scope."""
    tp = 0
    fn = 0
    fp = 0
    tn = 0

    for sid in skill_ids:
        gt_labels = gt_label_map.get(sid, set()) & compare_labels
        pred_labels = pred.get(sid, set()) & compare_labels
        for label in compare_labels:
            if label in gt_labels and label in pred_labels:
                tp += 1
            elif label in gt_labels and label not in pred_labels:
                fn += 1
            elif label not in gt_labels and label in pred_labels:
                fp += 1
            else:
                tn += 1

    precision = _safe_div(tp, tp + fp)
    recall = _safe_div(tp, tp + fn)
    f1 = _f1(tp, fp, fn)
    fpr = _safe_div(fp, fp + tn)
    fnr = _safe_div(fn, fn + tp)

    return {
        "system": name,
        "scope_skills": str(len(skill_ids)),
        "gt_positives": str(sum(len(gt_label_map.get(sid, set()) & compare_labels) for sid in skill_ids)),
        "pred_positives": str(sum(len(pred.get(sid, set()) & compare_labels) for sid in skill_ids)),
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


def compute_metrics(
    skill_ids: List[str],
    gt_positive_ids: Set[str],
    pred: Dict[str, Set[str]],
    name: str,
    compare_labels: frozenset[str],
) -> Dict[str, str]:
    """Compute TP, FP, FN, Precision, Recall, F1 for a predictor."""
    pred_pos = {sid for sid in skill_ids if _has_detection(pred.get(sid, set()), compare_labels)}
    return compute_positive_metrics(skill_ids, gt_positive_ids, pred_pos, name)


def build_matrix(
    skill_ids: List[str],
    gt_positive_ids: Set[str],
    gt_label_map: Dict[str, Set[str]],
    vt_positive_ids: Set[str],
    vt_scanned_ids: Set[str],
    pipeline: Dict[str, Set[str]],
    iteration: Dict[str, Set[str]],
    semia: Dict[str, Set[str]],
    gpt53: Dict[str, Set[str]],
    kimi: Dict[str, Set[str]],
    sonnet: Dict[str, Set[str]],
    gpt54: Dict[str, Set[str]],
    deepseekv4: Dict[str, Set[str]],
    compare_labels: frozenset[str],
) -> List[Dict[str, str]]:
    """Build a per-skill comparison matrix across all available systems."""
    rows: List[Dict[str, str]] = []
    for sid in skill_ids:
        gt_labels = gt_label_map.get(sid, set()) & compare_labels
        pipeline_labels = pipeline.get(sid, set()) & compare_labels
        iteration_labels = iteration.get(sid, set()) & compare_labels
        semia_labels = semia.get(sid, set()) & compare_labels
        gpt53_labels = gpt53.get(sid, set()) & compare_labels
        kimi_labels = kimi.get(sid, set()) & compare_labels
        sonnet_labels = sonnet.get(sid, set()) & compare_labels
        gpt54_labels = gpt54.get(sid, set()) & compare_labels
        deepseekv4_labels = deepseekv4.get(sid, set()) & compare_labels
        in_vt = sid in vt_scanned_ids

        rows.append({
            "skill_id": sid,
            "gt": "1" if sid in gt_positive_ids else "0",
            "gt_labels": _labels_str(gt_labels),
            "vt_scanned": "1" if in_vt else "0",
            "vt": "1" if sid in vt_positive_ids else ("0" if in_vt else ""),
            "pipeline": "1" if pipeline_labels else "0",
            "pipeline_labels": _labels_str(pipeline_labels),
            "iteration": "1" if iteration_labels else "0",
            "iteration_labels": _labels_str(iteration_labels),
            "semia": "1" if semia_labels else "0",
            "semia_labels": _labels_str(semia_labels),
            "gpt53": "1" if gpt53_labels else "0",
            "gpt53_labels": _labels_str(gpt53_labels),
            "kimi": "1" if kimi_labels else "0",
            "kimi_labels": _labels_str(kimi_labels),
            "sonnet": "1" if sonnet_labels else "0",
            "sonnet_labels": _labels_str(sonnet_labels),
            "gpt54": "1" if gpt54_labels else "0",
            "gpt54_labels": _labels_str(gpt54_labels),
            "deepseekv4": "1" if deepseekv4_labels else "0",
            "deepseekv4_labels": _labels_str(deepseekv4_labels),
        })

    return rows


def print_comparison(metrics_list: List[Dict[str, str]]) -> None:
    """Print comparison table."""
    print()
    print("=" * 100)
    print("  Ablation Study Comparison (skill-level binary)")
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


def print_comparison_with_level(metrics_list: List[Dict[str, str]], metric_level: str) -> None:
    """Print comparison table with explicit metric level in the title."""
    print()
    print("=" * 100)
    title = "label-level" if metric_level == "label" else "skill-level binary"
    print(f"  Ablation Study Comparison ({title})")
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
    scope_group = parser.add_mutually_exclusive_group(required=True)
    scope_group.add_argument(
        "--scope", type=Path,
        help="Path to scope file (e.g., scope/dev_dataset.scope)"
    )
    scope_group.add_argument(
        "--skill", type=str,
        help="Single skill id (e.g., owner/slug)"
    )
    parser.add_argument(
        "--pipeline-dir", type=Path, default=None,
        help="Path to pipeline ablation output directory"
    )
    parser.add_argument(
        "--semia-dir", type=Path, default=None,
        help="Path to Semia stage3 output directory (optional, for comparison)"
    )
    parser.add_argument(
        "--gpt53-dir", type=Path, default=None,
        help="Path to GPT-5.3 pipeline ablation stage3 output directory"
    )
    parser.add_argument(
        "--iteration-dir", type=Path, default=None,
        help="Path to iteration ablation stage3 output directory"
    )
    parser.add_argument(
        "--kimi-dir", type=Path, default=None,
        help="Path to Kimi K2 pipeline ablation stage3 output directory"
    )
    parser.add_argument(
        "--sonnet-dir", type=Path, default=None,
        help="Path to Claude Sonnet pipeline ablation stage3 output directory"
    )
    parser.add_argument(
        "--gpt54-dir", type=Path, default=None,
        help="Path to GPT-5.4 pipeline ablation stage3 output directory"
    )
    parser.add_argument(
        "--deepseekv4-dir", type=Path, default=None,
        help="Path to DeepSeek V4 Pro pipeline ablation stage3 output directory"
    )
    parser.add_argument(
        "--vt-csv", type=Path, default=None,
        help="VT benchmark CSV with skill_id/is_malicious columns"
    )
    parser.add_argument(
        "--ground-truth", type=Path, default=None,
        help="Path to ground truth positive scope file (default: scope/github_issues.scope)"
    )
    parser.add_argument(
        "--ground-truth-csv", type=Path, default=None,
        help="CSV file containing ground truth labels by skill_id"
    )
    parser.add_argument(
        "--ground-truth-column", type=str, default=None,
        help="CSV column containing semicolon-delimited ground truth labels (used with --ground-truth-csv)"
    )
    parser.add_argument(
        "--metric-level", choices=("skill", "label"), default="skill",
        help="Whether to compare systems at skill-level binary or label-level"
    )
    parser.add_argument(
        "--output", type=Path, default=None,
        help="Output CSV path for summary comparison results"
    )
    parser.add_argument(
        "--matrix-output", type=Path, default=None,
        help="Output CSV path for per-skill comparison matrix"
    )

    args = parser.parse_args()

    # Determine dataset name and compare labels
    if args.scope:
        scope_file = REPO_ROOT / args.scope if not args.scope.is_absolute() else args.scope
        skill_ids = load_scope(scope_file)
        dataset_name = scope_file.stem
        print(f"Scope: {len(skill_ids)} skills from {scope_file.name}")
    else:
        skill_ids = [args.skill]
        dataset_name = ""
        print(f"Scope: 1 skill ({args.skill})")

    compare_labels = compare_labels_for(dataset_name)
    label_mode = "malicious only" if dataset_name in _DEV_DATASETS else "all (malicious + vulnerable)"
    print(f"Compare labels: {label_mode} ({len(compare_labels)} labels)")

    canonical = REPO_ROOT / "resources/sample_data" / f"{dataset_name}_labels_adjudicated.csv"
    use_adjudicated = dataset_name in SAMPLES and not args.ground_truth and (
        args.ground_truth_csv is None or
        (REPO_ROOT / args.ground_truth_csv).resolve() == canonical.resolve()
    )
    if args.metric_level == "label" and not args.ground_truth_csv and not use_adjudicated:
        parser.error("--metric-level label requires --ground-truth-csv with per-label annotations")

    # Load ground truth
    if use_adjudicated:
        column = args.ground_truth_column or "final_labels"
        rows = adjudicated(dataset_name, skill_ids)
        gt_label_map = {sid: labels for sid, row in rows.items() if (labels := label_set(row[column]))}
        gt_positive_ids = set(gt_label_map)
        gt_source = f"{canonical.name}:{column}"
    elif args.ground_truth_csv:
        gt_path = REPO_ROOT / args.ground_truth_csv
        column = args.ground_truth_column or "label"
        gt_label_map = load_ground_truth_label_map(gt_path, column, compare_labels)
        gt_positive_ids = set(gt_label_map)
        gt_source = f"{gt_path.name}:{column}"
    else:
        gt_path = REPO_ROOT / (args.ground_truth or DEFAULT_GROUND_TRUTH)
        gt_positive_ids = load_ground_truth(gt_path)
        gt_label_map = {sid: set() for sid in gt_positive_ids}
        gt_source = gt_path.name
    gt_pos_in_scope = gt_positive_ids & set(skill_ids)
    print(
        f"Ground truth: {len(gt_pos_in_scope)} positive, "
        f"{len(skill_ids) - len(gt_pos_in_scope)} safe ({gt_source})"
    )

    # Load ablation results
    metrics_list = []
    vt_positive_ids: Set[str] = set()
    vt_scanned_ids: Set[str] = set()
    pipeline: Dict[str, Set[str]] = {}
    iteration: Dict[str, Set[str]] = {}
    semia: Dict[str, Set[str]] = {}
    gpt53: Dict[str, Set[str]] = {}
    kimi: Dict[str, Set[str]] = {}
    sonnet: Dict[str, Set[str]] = {}
    gpt54: Dict[str, Set[str]] = {}
    deepseekv4: Dict[str, Set[str]] = {}

    if not any([
        args.pipeline_dir,
        args.iteration_dir,
        args.gpt53_dir,
        args.semia_dir,
        args.kimi_dir,
        args.sonnet_dir,
        args.gpt54_dir,
        args.deepseekv4_dir,
        args.vt_csv,
    ]):
        parser.error(
            "at least one of --pipeline-dir, --iteration-dir, --gpt53-dir, --kimi-dir, --sonnet-dir, --gpt54-dir, --deepseekv4-dir, --semia-dir, or --vt-csv is required"
        )

    if args.vt_csv:
        if args.metric_level == "label":
            parser.error("VT does not support --metric-level label because benchmark_vts.csv has no label-level annotations")
        vt_path = REPO_ROOT / args.vt_csv if not args.vt_csv.is_absolute() else args.vt_csv
        vt_positive_ids, vt_scanned_ids = load_vt_labels(vt_path)
        vt_positive_ids &= set(skill_ids)
        vt_scanned_ids &= set(skill_ids)
        vt_skill_ids = [sid for sid in skill_ids if sid in vt_scanned_ids]
        print(
            f"VT: {len(vt_positive_ids)} positive predictions "
            f"({len(vt_scanned_ids)}/{len(skill_ids)} scanned)"
        )

        vt_metrics = compute_positive_metrics(vt_skill_ids, gt_positive_ids, vt_positive_ids, "vt")
        metrics_list.append(vt_metrics)

    if args.pipeline_dir:
        pipeline_dir = REPO_ROOT / args.pipeline_dir if not args.pipeline_dir.is_absolute() else args.pipeline_dir
        pipeline = load_pipeline_labels(pipeline_dir, compare_labels, set(skill_ids))
        missing = set(skill_ids) - pipeline.keys()
        if missing:
            parser.error(f"Missing direct judgments for {len(missing)} skills, including {min(missing)}")
        pipeline = {sid: pipeline[sid] for sid in skill_ids}
        abl_pos = sum(1 for sid in skill_ids if _has_detection(pipeline.get(sid, set()), compare_labels))
        print(f"Pipeline ablation: {abl_pos} positive predictions")

        if args.metric_level == "label":
            abl_metrics = compute_label_metrics(skill_ids, gt_label_map, pipeline, "pipeline", compare_labels)
        else:
            abl_metrics = compute_metrics(skill_ids, gt_positive_ids, pipeline, "pipeline", compare_labels)
        metrics_list.append(abl_metrics)

    if args.iteration_dir:
        iteration_dir = REPO_ROOT / args.iteration_dir if not args.iteration_dir.is_absolute() else args.iteration_dir
        iteration = load_stage3_labels(iteration_dir, compare_labels)
        iteration = {k: v for k, v in iteration.items() if k in set(skill_ids)}
        it_pos = sum(1 for sid in skill_ids if _has_detection(iteration.get(sid, set()), compare_labels))
        print(f"Iteration ablation: {it_pos} positive predictions")

        if args.metric_level == "label":
            it_metrics = compute_label_metrics(skill_ids, gt_label_map, iteration, "iteration", compare_labels)
        else:
            it_metrics = compute_metrics(skill_ids, gt_positive_ids, iteration, "iteration", compare_labels)
        metrics_list.append(it_metrics)

    # Semia metrics (if provided)
    if args.semia_dir:
        semia_dir = REPO_ROOT / args.semia_dir if not args.semia_dir.is_absolute() else args.semia_dir
        semia = load_stage3_labels(semia_dir, compare_labels)
        semia = {k: v for k, v in semia.items() if k in set(skill_ids)}
        sm_pos = sum(1 for sid in skill_ids if _has_detection(semia.get(sid, set()), compare_labels))
        print(f"Semia: {sm_pos} positive predictions")

        if args.metric_level == "label":
            sm_metrics = compute_label_metrics(skill_ids, gt_label_map, semia, "semia", compare_labels)
        else:
            sm_metrics = compute_metrics(skill_ids, gt_positive_ids, semia, "semia", compare_labels)
        metrics_list.append(sm_metrics)

    # GPT-5.3 ablation metrics (if provided)
    if args.gpt53_dir:
        gpt53_dir = REPO_ROOT / args.gpt53_dir if not args.gpt53_dir.is_absolute() else args.gpt53_dir
        gpt53 = load_stage3_labels(gpt53_dir, compare_labels)
        gpt53 = {k: v for k, v in gpt53.items() if k in set(skill_ids)}
        pl_pos = sum(1 for sid in skill_ids if _has_detection(gpt53.get(sid, set()), compare_labels))
        print(f"GPT-5.3 ablation: {pl_pos} positive predictions")

        if args.metric_level == "label":
            pl_metrics = compute_label_metrics(skill_ids, gt_label_map, gpt53, "gpt53", compare_labels)
        else:
            pl_metrics = compute_metrics(skill_ids, gt_positive_ids, gpt53, "gpt53", compare_labels)
        metrics_list.append(pl_metrics)

    # Kimi ablation metrics (if provided)
    if args.kimi_dir:
        kimi_dir = REPO_ROOT / args.kimi_dir if not args.kimi_dir.is_absolute() else args.kimi_dir
        kimi = load_stage3_labels(kimi_dir, compare_labels)
        kimi = {k: v for k, v in kimi.items() if k in set(skill_ids)}
        km_pos = sum(1 for sid in skill_ids if _has_detection(kimi.get(sid, set()), compare_labels))
        print(f"Kimi ablation: {km_pos} positive predictions")

        if args.metric_level == "label":
            km_metrics = compute_label_metrics(skill_ids, gt_label_map, kimi, "kimi", compare_labels)
        else:
            km_metrics = compute_metrics(skill_ids, gt_positive_ids, kimi, "kimi", compare_labels)
        metrics_list.append(km_metrics)

    # Sonnet ablation metrics (if provided)
    if args.sonnet_dir:
        sonnet_dir = REPO_ROOT / args.sonnet_dir if not args.sonnet_dir.is_absolute() else args.sonnet_dir
        sonnet = load_stage3_labels(sonnet_dir, compare_labels)
        sonnet = {k: v for k, v in sonnet.items() if k in set(skill_ids)}
        sn_pos = sum(1 for sid in skill_ids if _has_detection(sonnet.get(sid, set()), compare_labels))
        print(f"Sonnet ablation: {sn_pos} positive predictions")

        if args.metric_level == "label":
            sn_metrics = compute_label_metrics(skill_ids, gt_label_map, sonnet, "sonnet", compare_labels)
        else:
            sn_metrics = compute_metrics(skill_ids, gt_positive_ids, sonnet, "sonnet", compare_labels)
        metrics_list.append(sn_metrics)

    # GPT-5.4 ablation metrics (if provided)
    if args.gpt54_dir:
        gpt54_dir = REPO_ROOT / args.gpt54_dir if not args.gpt54_dir.is_absolute() else args.gpt54_dir
        gpt54 = load_stage3_labels(gpt54_dir, compare_labels)
        gpt54 = {k: v for k, v in gpt54.items() if k in set(skill_ids)}
        g54_pos = sum(1 for sid in skill_ids if _has_detection(gpt54.get(sid, set()), compare_labels))
        print(f"GPT-5.4 ablation: {g54_pos} positive predictions")

        if args.metric_level == "label":
            g54_metrics = compute_label_metrics(skill_ids, gt_label_map, gpt54, "gpt54", compare_labels)
        else:
            g54_metrics = compute_metrics(skill_ids, gt_positive_ids, gpt54, "gpt54", compare_labels)
        metrics_list.append(g54_metrics)

    if args.deepseekv4_dir:
        deepseekv4_dir = REPO_ROOT / args.deepseekv4_dir if not args.deepseekv4_dir.is_absolute() else args.deepseekv4_dir
        deepseekv4 = load_stage3_labels(deepseekv4_dir, compare_labels)
        deepseekv4 = {k: v for k, v in deepseekv4.items() if k in set(skill_ids)}
        ds_pos = sum(1 for sid in skill_ids if _has_detection(deepseekv4.get(sid, set()), compare_labels))
        print(f"DeepSeekV4 ablation: {ds_pos} positive predictions")

        if args.metric_level == "label":
            ds_metrics = compute_label_metrics(skill_ids, gt_label_map, deepseekv4, "deepseekv4", compare_labels)
        else:
            ds_metrics = compute_metrics(skill_ids, gt_positive_ids, deepseekv4, "deepseekv4", compare_labels)
        metrics_list.append(ds_metrics)

    # Print comparison
    print_comparison_with_level(metrics_list, args.metric_level)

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

    if args.matrix_output:
        matrix_output_path = (
            REPO_ROOT / args.matrix_output if not args.matrix_output.is_absolute() else args.matrix_output
        )
        matrix_output_path.parent.mkdir(parents=True, exist_ok=True)

        matrix_rows = build_matrix(
            skill_ids,
            gt_positive_ids,
            gt_label_map,
            vt_positive_ids,
            vt_scanned_ids,
            pipeline,
            iteration,
            semia,
            gpt53,
            kimi,
            sonnet,
            gpt54,
            deepseekv4,
            compare_labels,
        )
        matrix_cols = [
            "skill_id",
            "gt",
            "gt_labels",
            "vt_scanned",
            "vt",
            "pipeline",
            "pipeline_labels",
            "iteration",
            "iteration_labels",
            "semia",
            "semia_labels",
            "gpt53",
            "gpt53_labels",
            "kimi",
            "kimi_labels",
            "sonnet",
            "sonnet_labels",
            "gpt54",
            "gpt54_labels",
            "deepseekv4",
            "deepseekv4_labels",
        ]
        with open(matrix_output_path, "w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=matrix_cols)
            writer.writeheader()
            writer.writerows(matrix_rows)
        print(f"Matrix written to: {matrix_output_path}")


if __name__ == "__main__":
    main()
