#!/usr/bin/env python3
"""Compare GitHub human labels, VT labels, and Semia Stage3 labels.

Label-set comparison: metrics are computed over malicious labels only,
not just a binary "flagged or clean" decision. `unclassify` and all
vulnerable-only labels are excluded from the comparison.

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
    "hidden_prerequisites_shadow_credentials",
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


def _compute_label_metrics(
    skill_ids: list[str],
    human: dict[str, set[str]],
    pred: dict[str, set[str]],
) -> dict[str, str]:
    gt_positive_skills = 0
    gt_label_total = 0
    pred_label_total = 0
    tp = 0
    fn = 0
    fp = 0
    exact_match_skills = 0
    exact_match_gt_positive_skills = 0
    jaccard_total = 0.0
    jaccard_gt_positive_total = 0.0

    for sid in skill_ids:
        gt = human.get(sid, set())
        pred_labels = pred.get(sid, set())
        pair_tp, pair_fn, pair_fp = _label_match_counts(gt, pred_labels)

        gt_label_total += len(gt)
        pred_label_total += len(pred_labels)
        tp += pair_tp
        fn += pair_fn
        fp += pair_fp

        exact = gt == pred_labels
        exact_match_skills += int(exact)

        jaccard = _jaccard(gt, pred_labels)
        jaccard_total += jaccard

        if gt:
            gt_positive_skills += 1
            exact_match_gt_positive_skills += int(exact)
            jaccard_gt_positive_total += jaccard

    precision = _safe_div(tp, tp + fp)
    recall = _safe_div(tp, tp + fn)
    f1 = _f1(tp, fp, fn)

    return {
        "scope_skills": str(len(skill_ids)),
        "gt_positive_skills": str(gt_positive_skills),
        "gt_label_total": str(gt_label_total),
        "pred_label_total": str(pred_label_total),
        "tp": str(tp),
        "fn": str(fn),
        "fp": str(fp),
        "precision": f"{precision:.4f}",
        "recall": f"{recall:.4f}",
        "f1": f"{f1:.4f}",
        "exact_match_skills": str(exact_match_skills),
        "exact_match_rate": f"{_safe_div(exact_match_skills, len(skill_ids)):.4f}",
        "exact_match_gt_positive_skills": str(exact_match_gt_positive_skills),
        "exact_match_gt_positive_rate": f"{_safe_div(exact_match_gt_positive_skills, gt_positive_skills):.4f}",
        "mean_jaccard": f"{_safe_div(jaccard_total, len(skill_ids)):.4f}",
        "mean_jaccard_gt_positive": f"{_safe_div(jaccard_gt_positive_total, gt_positive_skills):.4f}",
    }


def compute_summary(
    skill_ids: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> list[dict[str, str]]:
    """Label-level summary over detection-label set matches."""

    # -- VT (filtered to scanned skills) --
    vt_scope = [sid for sid in skill_ids if sid in vt_scanned]
    vt_metrics = _compute_label_metrics(vt_scope, human, vt)

    # -- Semia (all skills) --
    sm_metrics = _compute_label_metrics(skill_ids, human, semia)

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
    print("  Overall Summary  (label-level, malicious labels only)")
    print("=" * 120)
    print()
    print(
        f"    {'system':<8} {'skills':>6} {'GT+':>4} {'GTlbl':>6} {'Predlbl':>7}"
        f" {'TP':>4} {'FN':>4} {'FP':>4} {'precision':>10} {'recall':>8} {'F1':>8}"
    )
    print(
        f"    {'─'*8} {'─'*6} {'─'*4} {'─'*6} {'─'*7}"
        f" {'─'*4} {'─'*4} {'─'*4} {'─'*10} {'─'*8} {'─'*8}"
    )
    for row in summary:
        print(
            f"    {row['system']:<8} {row['scope_skills']:>6} {row['gt_positive_skills']:>4}"
            f" {row['gt_label_total']:>6} {row['pred_label_total']:>7}"
            f" {row['tp']:>4} {row['fn']:>4} {row['fp']:>4}"
            f" {_pct(float(row['precision'])):>10}"
            f" {_pct(float(row['recall'])):>8}"
            f" {_pct(float(row['f1'])):>8}"
        )

    print()
    print("  Set-Match Quality")
    print()
    print(
        f"    {'system':<8} {'exact(all)':>10} {'exact(GT+)':>11}"
        f" {'mean-J(all)':>12} {'mean-J(GT+)':>12}"
    )
    print(
        f"    {'─'*8} {'─'*10} {'─'*11} {'─'*12} {'─'*12}"
    )
    for row in summary:
        print(
            f"    {row['system']:<8}"
            f" {_pct(float(row['exact_match_rate'])):>10}"
            f" {_pct(float(row['exact_match_gt_positive_rate'])):>11}"
            f" {_pct(float(row['mean_jaccard'])):>12}"
            f" {_pct(float(row['mean_jaccard_gt_positive'])):>12}"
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
        "gt_label_total",
        "pred_label_total",
        "tp",
        "fn",
        "fp",
        "precision",
        "recall",
        "f1",
        "exact_match_skills",
        "exact_match_rate",
        "exact_match_gt_positive_skills",
        "exact_match_gt_positive_rate",
        "mean_jaccard",
        "mean_jaccard_gt_positive",
    ]
    with open(output_summary, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=summary_cols)
        writer.writeheader()
        writer.writerows(summary)
    print(f"Summary → {output_summary}")

    print_report(skill_ids, human, vt, semia, vt_scanned_in_scope)


if __name__ == "__main__":
    main()
