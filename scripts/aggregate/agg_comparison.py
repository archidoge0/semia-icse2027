#!/usr/bin/env python3
"""Compare human labels, VT labels, and Semia Stage3 labels.

Matrix output stays label-level over compare labels. Summary output is
binary at the skill level: flagged yes/no.

VT coverage: skills not present in VT at all are excluded from VT
metrics (neither numerator nor denominator).  Semia is assumed to have
scanned every skill in scope.

Usage:
    uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_mini_dataset.scope
    uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_dataset.scope
    uv run python scripts/aggregate/agg_comparison.py --scope scope/vt_stratified_sample.scope
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from semia_audit.labels import ALL_LABELS, MALICIOUS_LABELS

REPO_ROOT = Path(__file__).resolve().parents[2]

ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
SAMPLE_DATA_DIR = REPO_ROOT / "resources" / "sample_data"

LABEL_SEPARATOR = ";"

_DEV_DATASETS = frozenset({"dev_dataset", "dev_mini_dataset"})


def compare_labels_for(dataset_name: str) -> frozenset[str]:
    if dataset_name in _DEV_DATASETS:
        return frozenset(MALICIOUS_LABELS)
    return frozenset(ALL_LABELS)


# ── Loaders ──────────────────────────────────────────────────────────


def load_scope(scope_file: Path) -> list[str]:
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def load_human_labels() -> set[str]:
    """Return set of skill_ids marked as malicious in GitHub issues benchmark."""
    return {
        sid for sid, is_malicious in load_github_label_map().items()
        if is_malicious
    }


def load_github_label_map() -> dict[str, bool]:
    """Return GitHub benchmark labels keyed by skill_id."""
    if not ISSUES_CSV.exists():
        return {}
    result: dict[str, bool] = {}
    with open(ISSUES_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if sid:
                result[sid] = row.get("is_malicious", "").strip().lower() == "true"
    return result


def load_sample_data_b_labels(dataset_name: str) -> set[str]:
    """Return positives from resources/sample_data/<dataset>_comparison.csv b_labels."""
    sample_csv = SAMPLE_DATA_DIR / f"{dataset_name}_comparison.csv"
    if not sample_csv.exists():
        return set()
    result: set[str] = set()
    with open(sample_csv, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            labels = row.get("b_labels", "").strip()
            if sid and labels:
                result.add(sid)
    return result


def summary_ground_truth_for(dataset_name: str) -> tuple[set[str], str]:
    """Return skill-level GT positives and a short source name for summary metrics."""
    if dataset_name in _DEV_DATASETS:
        return load_human_labels(), "github_issues"
    return load_sample_data_b_labels(dataset_name), "b_labels"


def load_vt_labels() -> tuple[set[str], set[str]]:
    """Return (malicious_sids, vt_scanned_sids) from benchmark_vts.csv."""
    if not VTS_CSV.exists():
        return set(), set()
    malicious: set[str] = set()
    scanned: set[str] = set()
    with open(VTS_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            scanned.add(sid)
            if row.get("is_malicious", "").strip().lower() == "true":
                malicious.add(sid)
    return malicious, scanned


def load_semia_labels(
    stage3_dir: Path,
    compare_labels: frozenset[str],
) -> dict[str, set[str]]:
    """Load Stage3 labels filtered to compare_labels."""
    result: dict[str, set[str]] = {}
    if not stage3_dir.exists():
        return result
    for skill_dir in sorted(stage3_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        labels_csv = skill_dir / "stage3_labels.csv"
        if not labels_csv.exists():
            continue
        owner, slug = skill_dir.name.split("__", 1)
        sid = f"{owner}/{slug}"
        with open(labels_csv, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                lb = row.get("label", "").strip()
                if lb in compare_labels:
                    result.setdefault(sid, set()).add(lb)
    return result


# ── Matrix ───────────────────────────────────────────────────────────


def _labels_str(labels: set[str]) -> str:
    return LABEL_SEPARATOR.join(sorted(labels)) or ""


def _labels_pretty(labels: set[str]) -> str:
    return ", ".join(sorted(labels)) or "-"


def build_matrix(
    skill_ids: list[str],
    human: set[str],
    vt: set[str],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
    compare_labels: frozenset[str],
) -> list[dict[str, str]]:
    """One row per skill with binary github/vt and label-level semia."""
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        gt_pos = sid in human
        in_vt = sid in vt_scanned
        vt_pos = sid in vt if in_vt else False
        sm_labels = semia.get(sid, set())

        rows.append({
            "skill_id": sid,
            "github": "1" if gt_pos else "0",
            "vt_scanned": "1" if in_vt else "0",
            "vt": "1" if vt_pos else ("0" if in_vt else ""),
            "semia": "1" if bool(sm_labels & compare_labels) else "0",
            "semia_labels": _labels_str(sm_labels),
        })
    return rows


# ── Metrics ──────────────────────────────────────────────────────────


def _safe_div(num: float, den: float) -> float:
    return num / den if den else 0.0


def _f1(tp: int, fp: int, fn: int) -> float:
    prec = _safe_div(tp, tp + fp)
    rec = _safe_div(tp, tp + fn)
    return _safe_div(2 * prec * rec, prec + rec)


def _pct(val: float) -> str:
    return f"{val * 100:.1f}%"


def _compute_binary_metrics(
    skill_ids: list[str],
    gt_positive: set[str],
    pred_positive: set[str],
) -> dict[str, str]:
    gt_positive_skills = 0
    pred_positive_skills = 0
    tp = 0
    fn = 0
    fp = 0
    tn = 0

    for sid in skill_ids:
        is_gt = sid in gt_positive
        is_pred = sid in pred_positive

        if is_gt:
            gt_positive_skills += 1
        if is_pred:
            pred_positive_skills += 1

        if is_gt and is_pred:
            tp += 1
        elif is_gt and not is_pred:
            fn += 1
        elif not is_gt and is_pred:
            fp += 1
        else:
            tn += 1

    precision = _safe_div(tp, tp + fp)
    recall = _safe_div(tp, tp + fn)
    f1 = _f1(tp, fp, fn)
    accuracy = _safe_div(tp + tn, len(skill_ids))
    fpr = _safe_div(fp, fp + tn)
    fnr = _safe_div(fn, fn + tp)

    return {
        "scope_skills": str(len(skill_ids)),
        "gt_positive_skills": str(gt_positive_skills),
        "pred_positive_skills": str(pred_positive_skills),
        "tp": str(tp),
        "fn": str(fn),
        "fp": str(fp),
        "tn": str(tn),
        "precision": f"{precision:.4f}",
        "recall": f"{recall:.4f}",
        "f1": f"{f1:.4f}",
        "accuracy": f"{accuracy:.4f}",
        "fpr": f"{fpr:.4f}",
        "fnr": f"{fnr:.4f}",
    }


def compute_summary(
    skill_ids: list[str],
    human: set[str],
    vt: set[str],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
    compare_labels: frozenset[str],
) -> list[dict[str, str]]:
    """Binary skill-level summary over detection."""

    # -- VT (filtered to scanned skills) --
    vt_scope = [sid for sid in skill_ids if sid in vt_scanned]
    vt_metrics = _compute_binary_metrics(vt_scope, human, vt)

    # -- Semia (all skills) --
    semia_positive = {sid for sid, labels in semia.items() if labels & compare_labels}
    sm_metrics = _compute_binary_metrics(skill_ids, human, semia_positive)

    return [
        {
            "system": "vt",
            **vt_metrics,
        },
        {
            "system": "semia",
            **sm_metrics,
        },
    ]


# ── Report ───────────────────────────────────────────────────────────


def print_report(
    skill_ids: list[str],
    effective_human: set[str],
    summary_gt_source: str,
    vt: set[str],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
    compare_labels: frozenset[str],
) -> None:
    print()
    print("=" * 100)
    print("  Per-Skill Detection")
    print("=" * 100)

    for sid in skill_ids:
        gt_pos = sid in effective_human
        in_vt = sid in vt_scanned
        vt_pos = sid in vt if in_vt else None
        sm_labels = semia.get(sid, set())

        print(f"\n  {sid}")
        print(f"    GT:     {'malicious' if gt_pos else 'benign'}")
        print(f"    VT:     {'malicious' if vt_pos else 'benign' if in_vt else 'n/a'}")
        print(f"    Semia:  {_labels_pretty(sm_labels)}")

    # -- Overall summary --
    summary = compute_summary(skill_ids, effective_human, vt, semia, vt_scanned, compare_labels)

    print()
    print("=" * 120)
    print(f"  Overall Summary  (binary skill-level, GT={summary_gt_source})")
    print("=" * 120)
    print()
    print(
        f"    {'system':<8} {'skills':>6} {'GT+':>4} {'Pred+':>5}"
        f" {'TP':>4} {'FN':>4} {'FP':>4} {'TN':>4}"
        f" {'precision':>10} {'recall':>8} {'F1':>8} {'acc':>8}"
    )
    print(
        f"    {'─'*8} {'─'*6} {'─'*4} {'─'*5}"
        f" {'─'*4} {'─'*4} {'─'*4} {'─'*4}"
        f" {'─'*10} {'─'*8} {'─'*8} {'─'*8}"
    )
    for row in summary:
        print(
            f"    {row['system']:<8} {row['scope_skills']:>6} {row['gt_positive_skills']:>4}"
            f" {row['pred_positive_skills']:>5}"
            f" {row['tp']:>4} {row['fn']:>4} {row['fp']:>4} {row['tn']:>4}"
            f" {_pct(float(row['precision'])):>10}"
            f" {_pct(float(row['recall'])):>8}"
            f" {_pct(float(row['f1'])):>8}"
            f" {_pct(float(row['accuracy'])):>8}"
        )

    vt_skipped = [sid for sid in skill_ids if sid not in vt_scanned]
    if vt_skipped:
        print(f"\n  VT skipped ({len(vt_skipped)} skills not in VT scan):")
        for sid in vt_skipped:
            gt = "GT+" if sid in effective_human else "GT-"
            print(f"    {sid} [{gt}]")


# ── Main ─────────────────────────────────────────────────────────────


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Compare VT vs Semia detection on a scope.")
    p.add_argument(
        "--scope", required=True, type=Path,
        help="Path to scope file (e.g. scope/dev_mini_dataset.scope)",
    )
    return p.parse_args()


def main() -> None:
    args = parse_args()
    scope_file: Path = REPO_ROOT / args.scope if not args.scope.is_absolute() else args.scope

    # Derive dataset name and paths from scope filename
    # e.g. "dev_mini_dataset.scope" -> dataset_name = "dev_mini_dataset"
    dataset_name = scope_file.stem
    stage3_dir = REPO_ROOT / "output" / "stages" / dataset_name
    output_matrix = REPO_ROOT / "output" / f"{dataset_name}_comparison.csv"
    output_summary = REPO_ROOT / "output" / f"{dataset_name}_comparison_summary.csv"

    compare_labels = compare_labels_for(dataset_name)

    skill_ids = load_scope(scope_file)

    effective_human, summary_gt_source = summary_ground_truth_for(dataset_name)
    vt, vt_scanned = load_vt_labels()
    semia = load_semia_labels(stage3_dir, compare_labels)

    # Filter to scope
    scope_set = set(skill_ids)
    effective_human = effective_human & scope_set
    vt = vt & scope_set
    semia = {k: v for k, v in semia.items() if k in scope_set}
    vt_scanned_in_scope = vt_scanned & scope_set

    gt_pos = sum(1 for sid in skill_ids if sid in effective_human)
    label_mode = "malicious only" if dataset_name in _DEV_DATASETS else "all (malicious + vulnerable)"
    print(f"Scope: {len(skill_ids)} skills ({gt_pos} GT+) from {scope_file.name}")
    print(f"Summary GT source: {summary_gt_source}")
    print(f"Compare labels: {label_mode} ({len(compare_labels)} labels)")
    print(f"Stage3 dir: {stage3_dir}")
    print(f"VT scanned: {len(vt_scanned_in_scope)}/{len(skill_ids)} skills")
    print(f"Semia scanned: {len(skill_ids)}/{len(skill_ids)} skills")

    # Write hit matrix CSV
    matrix = build_matrix(skill_ids, effective_human, vt, semia, vt_scanned_in_scope, compare_labels)
    output_matrix.parent.mkdir(parents=True, exist_ok=True)
    cols = [
        "skill_id",
        "github",
        "vt_scanned",
        "vt",
        "semia",
        "semia_labels",
    ]
    with open(output_matrix, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        writer.writerows(matrix)
    print(f"\nMatrix → {output_matrix}")

    # Write summary CSV
    summary = compute_summary(skill_ids, effective_human, vt, semia, vt_scanned_in_scope, compare_labels)
    summary_cols = [
        "system",
        "scope_skills",
        "gt_positive_skills",
        "pred_positive_skills",
        "tp",
        "fn",
        "fp",
        "tn",
        "precision",
        "recall",
        "f1",
        "accuracy",
        "fpr",
        "fnr",
    ]
    with open(output_summary, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=summary_cols)
        writer.writeheader()
        writer.writerows(summary)
    print(f"Summary → {output_summary}")

    print_report(
        skill_ids,
        effective_human,
        summary_gt_source,
        vt,
        semia,
        vt_scanned_in_scope,
        compare_labels,
    )


if __name__ == "__main__":
    main()
