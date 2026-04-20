#!/usr/bin/env python3
"""Compare GitHub human labels, VT labels, and Semia Stage3 labels.

Matrix output stays label-level over malicious labels only. Summary output is
binary at the skill level: malicious yes/no.

VT coverage: skills not present in VT at all are excluded from VT
metrics (neither numerator nor denominator).  Semia is assumed to have
scanned every skill in scope.

Usage:
    uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_mini_dataset.scope
    uv run python scripts/aggregate/agg_comparison.py --scope scope/dev_dataset.scope
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"

LABEL_SEPARATOR = ";"

# Labels that count in this comparison.
COMPARE_LABELS = frozenset({
    "hidden_prerequisites",
    "shadow_credentials",
    "dangerous_execution_primitives",
    "obfuscation",
    "hardcoded_c2_communication",
    "dormant_malicious_payload",
})

# `unclassify` and all vulnerable-only labels remain excluded from comparison.


# ── Loaders ──────────────────────────────────────────────────────────


def load_scope(scope_file: Path) -> list[str]:
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def _has_detection(labels: set[str]) -> bool:
    return bool(labels & COMPARE_LABELS)


def _extract_detection(labels_str: str) -> set[str]:
    return {
        lb.strip()
        for lb in labels_str.split(LABEL_SEPARATOR)
        if lb.strip() in COMPARE_LABELS
    }


def _extract_all_detections(row: dict[str, str]) -> set[str]:
    return _extract_detection(row.get("malicious_labels", ""))


def load_human_labels() -> dict[str, set[str]]:
    """GitHub issue detection labels per skill_id."""
    if not ISSUES_CSV.exists():
        return {}
    result: dict[str, set[str]] = {}
    with open(ISSUES_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            detected = _extract_all_detections(row)
            if detected:
                result.setdefault(sid, set()).update(detected)
    return result


def load_vt_labels() -> tuple[dict[str, set[str]], set[str]]:
    """Return (detection_labels_dict, vt_scanned) from benchmark_vts.csv."""
    if not VTS_CSV.exists():
        return {}, set()
    result: dict[str, set[str]] = {}
    vt_scanned: set[str] = set()
    with open(VTS_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            vt_scanned.add(sid)
            detected = _extract_all_detections(row)
            if detected:
                result.setdefault(sid, set()).update(detected)
    return result, vt_scanned


def load_semia_labels(stage3_dir: Path) -> dict[str, set[str]]:
    """Load Stage3 malicious labels."""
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
                if lb in COMPARE_LABELS:
                    result.setdefault(sid, set()).add(lb)
    return result


# ── Matrix ───────────────────────────────────────────────────────────


def _label_match_counts(gt: set[str], pred: set[str]) -> tuple[int, int, int]:
    return len(gt & pred), len(gt - pred), len(pred - gt)


def _jaccard(gt: set[str], pred: set[str]) -> float:
    if not gt and not pred:
        return 1.0
    return _safe_div(len(gt & pred), len(gt | pred))


def _labels_str(labels: set[str]) -> str:
    return LABEL_SEPARATOR.join(sorted(labels)) or ""


def _labels_pretty(labels: set[str]) -> str:
    return ", ".join(sorted(labels)) or "-"


def build_matrix(
    skill_ids: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> list[dict[str, str]]:
    """One row per skill with label-set overlap details."""
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        gt = human.get(sid, set())
        in_vt = sid in vt_scanned
        vt_labels = vt.get(sid, set()) if in_vt else set()
        sm_labels = semia.get(sid, set())

        rows.append({
            "skill_id": sid,
            "github": "1" if _has_detection(gt) else "0",
            "vt_scanned": "1" if in_vt else "0",
            "vt": "1" if _has_detection(vt_labels) else ("0" if in_vt else ""),
            "semia": "1" if _has_detection(sm_labels) else "0",
            "github_labels": _labels_str(gt),
            "vt_labels": _labels_str(vt_labels) if in_vt else "",
            "semia_labels": _labels_str(sm_labels),
            "vt_exact_match": "1" if in_vt and gt == vt_labels else ("0" if in_vt else ""),
            "vt_jaccard": f"{_jaccard(gt, vt_labels):.4f}" if in_vt else "",
            "vt_match_labels": _labels_str(gt & vt_labels) if in_vt else "",
            "vt_missing_labels": _labels_str(gt - vt_labels) if in_vt else "",
            "vt_extra_labels": _labels_str(vt_labels - gt) if in_vt else "",
            "semia_exact_match": "1" if gt == sm_labels else "0",
            "semia_jaccard": f"{_jaccard(gt, sm_labels):.4f}",
            "semia_match_labels": _labels_str(gt & sm_labels),
            "semia_missing_labels": _labels_str(gt - sm_labels),
            "semia_extra_labels": _labels_str(sm_labels - gt),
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
    human: dict[str, set[str]],
    pred: dict[str, set[str]],
) -> dict[str, str]:
    gt_positive_skills = 0
    pred_positive_skills = 0
    tp = 0
    fn = 0
    fp = 0
    tn = 0

    for sid in skill_ids:
        gt_positive = _has_detection(human.get(sid, set()))
        pred_positive = _has_detection(pred.get(sid, set()))

        if gt_positive:
            gt_positive_skills += 1
        if pred_positive:
            pred_positive_skills += 1

        if gt_positive and pred_positive:
            tp += 1
        elif gt_positive and not pred_positive:
            fn += 1
        elif not gt_positive and pred_positive:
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
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> list[dict[str, str]]:
    """Binary skill-level summary over malicious yes/no detection."""

    # -- VT (filtered to scanned skills) --
    vt_scope = [sid for sid in skill_ids if sid in vt_scanned]
    vt_metrics = _compute_binary_metrics(vt_scope, human, vt)

    # -- Semia (all skills) --
    sm_metrics = _compute_binary_metrics(skill_ids, human, semia)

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
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> None:
    print()
    print("=" * 120)
    print("  Per-Skill Label Match  (comparison malicious labels only)")
    print("  exact = label set equality   jaccard = |intersection| / |union|")
    print("=" * 120)

    for sid in skill_ids:
        gt = human.get(sid, set())
        in_vt = sid in vt_scanned
        vt_labels = vt.get(sid, set()) if in_vt else set()
        sm_labels = semia.get(sid, set())

        print(f"\n  {sid}")
        print(f"    GitHub: {_labels_pretty(gt)}")

        if in_vt:
            print(f"    VT:     {_labels_pretty(vt_labels)}")
            print(
                f"      exact={'yes' if gt == vt_labels else 'no ':>3}"
                f"  jaccard={_pct(_jaccard(gt, vt_labels)):>6}"
                f"  match={_labels_pretty(gt & vt_labels)}"
                f"  missing={_labels_pretty(gt - vt_labels)}"
                f"  extra={_labels_pretty(vt_labels - gt)}"
            )
        else:
            print("    VT:     n/a")

        print(f"    Semia:  {_labels_pretty(sm_labels)}")
        print(
            f"      exact={'yes' if gt == sm_labels else 'no ':>3}"
            f"  jaccard={_pct(_jaccard(gt, sm_labels)):>6}"
            f"  match={_labels_pretty(gt & sm_labels)}"
            f"  missing={_labels_pretty(gt - sm_labels)}"
            f"  extra={_labels_pretty(sm_labels - gt)}"
        )

    # -- Overall summary --
    summary = compute_summary(skill_ids, human, vt, semia, vt_scanned)

    print()
    print("=" * 120)
    print("  Overall Summary  (binary skill-level malicious yes/no)")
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
            gt = "GT+" if _has_detection(human.get(sid, set())) else "GT-"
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

    skill_ids = load_scope(scope_file)

    human = load_human_labels()
    vt, vt_scanned = load_vt_labels()
    semia = load_semia_labels(stage3_dir)

    # Filter to scope
    scope_set = set(skill_ids)
    human = {k: v for k, v in human.items() if k in scope_set}
    vt = {k: v for k, v in vt.items() if k in scope_set}
    semia = {k: v for k, v in semia.items() if k in scope_set}
    vt_scanned_in_scope = vt_scanned & scope_set

    gt_pos = sum(1 for sid in skill_ids if _has_detection(human.get(sid, set())))
    gt_labels = sum(len(human.get(sid, set())) for sid in skill_ids)
    print(f"Scope: {len(skill_ids)} skills ({gt_pos} GT+, {gt_labels} GT labels) from {scope_file.name}")
    print(f"Stage3 dir: {stage3_dir}")
    print(f"VT scanned: {len(vt_scanned_in_scope)}/{len(skill_ids)} skills")
    print(f"Semia scanned: {len(skill_ids)}/{len(skill_ids)} skills")

    # Write hit matrix CSV
    matrix = build_matrix(skill_ids, human, vt, semia, vt_scanned_in_scope)
    output_matrix.parent.mkdir(parents=True, exist_ok=True)
    cols = [
        "skill_id",
        "github",
        "vt_scanned",
        "vt",
        "semia",
        "github_labels",
        "vt_labels",
        "semia_labels",
        "vt_exact_match",
        "vt_jaccard",
        "vt_match_labels",
        "vt_missing_labels",
        "vt_extra_labels",
        "semia_exact_match",
        "semia_jaccard",
        "semia_match_labels",
        "semia_missing_labels",
        "semia_extra_labels",
    ]
    with open(output_matrix, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        writer.writerows(matrix)
    print(f"\nMatrix → {output_matrix}")

    # Write summary CSV
    summary = compute_summary(skill_ids, human, vt, semia, vt_scanned_in_scope)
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

    print_report(skill_ids, human, vt, semia, vt_scanned_in_scope)


if __name__ == "__main__":
    main()
