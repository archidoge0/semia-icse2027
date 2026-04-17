#!/usr/bin/env python3
"""Compare GitHub human labels, VT labels, and Semia Stage3 labels.

Skill-level binary classification: a skill is flagged if it has **any**
benchmark detection label. `missing_human_gate` and `claim_violation`
count as detections; `unclassify` is still ignored.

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

# Labels that count as a malicious detection in this comparison.
DETECTION_LABELS = frozenset({
    "missing_human_gate",
    "hidden_prerequisites_shadow_credentials",
    "sensitive_local_resource_overreach",
    "dangerous_execution_primitives",
    "unverifiable_missing_artifacts",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "claim_violation",
    "obfuscation",
    "hardcoded_c2_communication",
    "dormant_malicious_payload",
})

# `unclassify` remains excluded from detection logic.


# ── Loaders ──────────────────────────────────────────────────────────


def load_scope(scope_file: Path) -> list[str]:
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def _has_detection(labels: set[str]) -> bool:
    return bool(labels & DETECTION_LABELS)


def _extract_detection(labels_str: str) -> set[str]:
    return {
        lb.strip()
        for lb in labels_str.split(LABEL_SEPARATOR)
        if lb.strip() in DETECTION_LABELS
    }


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
            detected = _extract_detection(row.get("malicious_labels", ""))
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
            detected = _extract_detection(row.get("malicious_labels", ""))
            if detected:
                result.setdefault(sid, set()).update(detected)
    return result, vt_scanned


def load_semia_labels(stage3_dir: Path) -> dict[str, set[str]]:
    """Load Stage3 detection labels."""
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
                if lb in DETECTION_LABELS:
                    result.setdefault(sid, set()).add(lb)
    return result


# ── Matrix ───────────────────────────────────────────────────────────


def build_matrix(
    skill_ids: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> list[dict[str, str]]:
    """One row per skill: binary flagged or not."""
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        in_vt = sid in vt_scanned
        rows.append({
            "skill_id": sid,
            "github": "1" if _has_detection(human.get(sid, set())) else "0",
            "vt": "1" if _has_detection(vt.get(sid, set())) else ("0" if in_vt else ""),
            "semia": "1" if _has_detection(semia.get(sid, set())) else "0",
            "github_labels": LABEL_SEPARATOR.join(sorted(human.get(sid, set()))) or "",
            "vt_labels": LABEL_SEPARATOR.join(sorted(vt.get(sid, set()))) or "",
            "semia_labels": LABEL_SEPARATOR.join(sorted(semia.get(sid, set()))) or "",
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


def compute_summary(
    skill_ids: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
    vt_scanned: set[str],
) -> list[dict[str, str]]:
    """Skill-level binary recall and F1 (detection labels only)."""

    # -- VT (filtered to scanned skills) --
    vt_scope = [sid for sid in skill_ids if sid in vt_scanned]
    vt_gt_pos = {sid for sid in vt_scope if _has_detection(human.get(sid, set()))}
    vt_pred_pos = {sid for sid in vt_scope if _has_detection(vt.get(sid, set()))}

    vt_tp = len(vt_gt_pos & vt_pred_pos)
    vt_fn = len(vt_gt_pos - vt_pred_pos)
    vt_fp = len(vt_pred_pos - vt_gt_pos)
    vt_recall = _safe_div(vt_tp, vt_tp + vt_fn)
    vt_prec = _safe_div(vt_tp, vt_tp + vt_fp)
    vt_f1 = _f1(vt_tp, vt_fp, vt_fn)

    # -- Semia (all skills) --
    sm_gt_pos = {sid for sid in skill_ids if _has_detection(human.get(sid, set()))}
    sm_pred_pos = {sid for sid in skill_ids if _has_detection(semia.get(sid, set()))}

    sm_tp = len(sm_gt_pos & sm_pred_pos)
    sm_fn = len(sm_gt_pos - sm_pred_pos)
    sm_fp = len(sm_pred_pos - sm_gt_pos)
    sm_recall = _safe_div(sm_tp, sm_tp + sm_fn)
    sm_prec = _safe_div(sm_tp, sm_tp + sm_fp)
    sm_f1 = _f1(sm_tp, sm_fp, sm_fn)

    return [
        {
            "system": "vt",
            "scope_skills": str(len(vt_scope)),
            "gt_positives": str(len(vt_gt_pos)),
            "tp": str(vt_tp),
            "fn": str(vt_fn),
            "fp": str(vt_fp),
            "precision": f"{vt_prec:.4f}",
            "recall": f"{vt_recall:.4f}",
            "f1": f"{vt_f1:.4f}",
        },
        {
            "system": "semia",
            "scope_skills": str(len(skill_ids)),
            "gt_positives": str(len(sm_gt_pos)),
            "tp": str(sm_tp),
            "fn": str(sm_fn),
            "fp": str(sm_fp),
            "precision": f"{sm_prec:.4f}",
            "recall": f"{sm_recall:.4f}",
            "f1": f"{sm_f1:.4f}",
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
    print("=" * 90)
    print("  Per-Skill Detection  (comparison detection labels only)")
    print("  +  = flagged   -  = clean   n/a = not scanned by VT")
    print("=" * 90)

    for sid in skill_ids:
        gh = "+" if _has_detection(human.get(sid, set())) else "-"
        in_vt = sid in vt_scanned
        vv = ("+" if _has_detection(vt.get(sid, set())) else "-") if in_vt else "n/a"
        sm = "+" if _has_detection(semia.get(sid, set())) else "-"

        gh_lbs = ", ".join(sorted(human.get(sid, set()))) or ""
        vt_lbs = ", ".join(sorted(vt.get(sid, set()))) or ""
        sm_lbs = ", ".join(sorted(semia.get(sid, set()))) or ""

        print(f"\n  {sid}")
        print(f"    GitHub: {gh:>3}  {gh_lbs}")
        print(f"    VT:     {vv:>3}  {vt_lbs}")
        print(f"    Semia:  {sm:>3}  {sm_lbs}")

    # -- Overall summary --
    summary = compute_summary(skill_ids, human, vt, semia, vt_scanned)

    print()
    print("=" * 90)
    print("  Overall Summary  (skill-level binary, detection labels only)")
    print("=" * 90)
    print()
    print(f"    {'system':<8} {'skills':>6} {'GT+':>4} {'TP':>4} {'FN':>4} {'FP':>4} {'precision':>10} {'recall':>8} {'F1':>8}")
    print(f"    {'─'*8} {'─'*6} {'─'*4} {'─'*4} {'─'*4} {'─'*4} {'─'*10} {'─'*8} {'─'*8}")
    for row in summary:
        print(
            f"    {row['system']:<8} {row['scope_skills']:>6} {row['gt_positives']:>4}"
            f" {row['tp']:>4} {row['fn']:>4} {row['fp']:>4}"
            f" {_pct(float(row['precision'])):>10}"
            f" {_pct(float(row['recall'])):>8}"
            f" {_pct(float(row['f1'])):>8}"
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
    print(f"Scope: {len(skill_ids)} skills ({gt_pos} GT+) from {scope_file.name}")
    print(f"Stage3 dir: {stage3_dir}")
    print(f"VT scanned: {len(vt_scanned_in_scope)}/{len(skill_ids)} skills")
    print(f"Semia scanned: {len(skill_ids)}/{len(skill_ids)} skills")

    # Write hit matrix CSV
    matrix = build_matrix(skill_ids, human, vt, semia, vt_scanned_in_scope)
    output_matrix.parent.mkdir(parents=True, exist_ok=True)
    cols = ["skill_id", "github", "vt", "semia", "github_labels", "vt_labels", "semia_labels"]
    with open(output_matrix, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        writer.writerows(matrix)
    print(f"\nMatrix → {output_matrix}")

    # Write summary CSV
    summary = compute_summary(skill_ids, human, vt, semia, vt_scanned_in_scope)
    summary_cols = ["system", "scope_skills", "gt_positives", "tp", "fn", "fp", "precision", "recall", "f1"]
    with open(output_summary, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=summary_cols)
        writer.writeheader()
        writer.writerows(summary)
    print(f"Summary → {output_summary}")

    print_report(skill_ids, human, vt, semia, vt_scanned_in_scope)


if __name__ == "__main__":
    main()
