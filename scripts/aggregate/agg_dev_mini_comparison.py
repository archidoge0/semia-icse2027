#!/usr/bin/env python3
"""Compare GitHub human labels, VT labels, and Semia Stage3 labels on dev_mini_dataset.

Outputs a per-detector hit matrix and miss-rate summary to
``output/dev_mini_comparison.csv`` and prints a report to stdout.

Usage:
    uv run python scripts/aggregate/agg_dev_mini_comparison.py
"""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

SCOPE_FILE = REPO_ROOT / "scope" / "dev_mini_dataset.scope"
ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
STAGE3_DIR = REPO_ROOT / "output" / "stages" / "dev_mini_dataset"
LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"

OUTPUT_MATRIX = REPO_ROOT / "output" / "dev_mini_comparison.csv"
OUTPUT_SUMMARY = REPO_ROOT / "output" / "dev_mini_comparison_summary.csv"

LABEL_SEPARATOR = ";"


def load_scope() -> list[str]:
    return [ln.strip() for ln in SCOPE_FILE.read_text().splitlines() if ln.strip()]


def load_canonical_labels() -> list[str]:
    labels = [ln.strip() for ln in LABELS_FILE.read_text().splitlines() if ln.strip()]
    return [lb for lb in labels if lb != "unclassify"]


def load_human_labels() -> dict[str, set[str]]:
    """Aggregate GitHub issue labels per skill_id."""
    if not ISSUES_CSV.exists():
        return {}
    result: dict[str, set[str]] = {}
    with open(ISSUES_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            for lb in row.get("malicious_labels", "").split(LABEL_SEPARATOR):
                lb = lb.strip()
                if lb and lb != "unclassify":
                    result.setdefault(sid, set()).add(lb)
    return result


def load_vt_labels() -> dict[str, set[str]]:
    """Aggregate VT labels per skill_id (a skill may have multiple VT rows)."""
    if not VTS_CSV.exists():
        return {}
    result: dict[str, set[str]] = {}
    with open(VTS_CSV, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if not sid:
                continue
            for lb in row.get("malicious_labels", "").split(LABEL_SEPARATOR):
                lb = lb.strip()
                if lb and lb != "unclassify":
                    result.setdefault(sid, set()).add(lb)
    return result


def load_semia_labels() -> dict[str, set[str]]:
    """Load Stage3 labels from stage3_labels.csv files."""
    result: dict[str, set[str]] = {}
    for skill_dir in sorted(STAGE3_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        labels_csv = skill_dir / "stage3_labels.csv"
        if not labels_csv.exists():
            continue
        stem = skill_dir.name
        owner, slug = stem.split("__", 1)
        sid = f"{owner}/{slug}"
        with open(labels_csv, encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                lb = row.get("label", "").strip()
                if lb and not lb.startswith("severity_") and lb != "unclassify":
                    result.setdefault(sid, set()).add(lb)
    return result


def build_matrix(
    skill_ids: list[str],
    detectors: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for sid in skill_ids:
        h = human.get(sid, set())
        v = vt.get(sid, set())
        s = semia.get(sid, set())
        for det in detectors:
            rows.append({
                "skill_id": sid,
                "detector": det,
                "github": "1" if det in h else "0",
                "vt": "1" if det in v else "0",
                "semia": "1" if det in s else "0",
            })
    return rows


def compute_summary(
    skill_ids: list[str],
    detectors: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
) -> list[dict[str, str]]:
    """Per-detector: TP/FN/FP counts and miss rate vs GitHub ground truth."""
    rows: list[dict[str, str]] = []
    for det in detectors:
        # GitHub positives for this detector
        gh_pos = {sid for sid in skill_ids if det in human.get(sid, set())}

        vt_pos = {sid for sid in skill_ids if det in vt.get(sid, set())}
        semia_pos = {sid for sid in skill_ids if det in semia.get(sid, set())}

        vt_tp = len(gh_pos & vt_pos)
        vt_fn = len(gh_pos - vt_pos)
        vt_fp = len(vt_pos - gh_pos)
        semia_tp = len(gh_pos & semia_pos)
        semia_fn = len(gh_pos - semia_pos)
        semia_fp = len(semia_pos - gh_pos)

        gh_count = len(gh_pos)
        vt_miss = f"{vt_fn}/{gh_count}" if gh_count else "-"
        semia_miss = f"{semia_fn}/{gh_count}" if gh_count else "-"

        rows.append({
            "detector": det,
            "github_count": str(gh_count),
            "vt_tp": str(vt_tp),
            "vt_fn": str(vt_fn),
            "vt_fp": str(vt_fp),
            "vt_miss_rate": vt_miss,
            "semia_tp": str(semia_tp),
            "semia_fn": str(semia_fn),
            "semia_fp": str(semia_fp),
            "semia_miss_rate": semia_miss,
        })

    # Totals: any-label flagged as malicious (skill-level)
    gh_flagged = {sid for sid in skill_ids if human.get(sid)}
    vt_flagged = {sid for sid in skill_ids if vt.get(sid)}
    semia_flagged = {sid for sid in skill_ids if semia.get(sid)}

    vt_tp_all = len(gh_flagged & vt_flagged)
    vt_fn_all = len(gh_flagged - vt_flagged)
    vt_fp_all = len(vt_flagged - gh_flagged)
    semia_tp_all = len(gh_flagged & semia_flagged)
    semia_fn_all = len(gh_flagged - semia_flagged)
    semia_fp_all = len(semia_flagged - gh_flagged)
    gh_all = len(gh_flagged)

    rows.append({
        "detector": "ANY (skill-level)",
        "github_count": str(gh_all),
        "vt_tp": str(vt_tp_all),
        "vt_fn": str(vt_fn_all),
        "vt_fp": str(vt_fp_all),
        "vt_miss_rate": f"{vt_fn_all}/{gh_all}" if gh_all else "-",
        "semia_tp": str(semia_tp_all),
        "semia_fn": str(semia_fn_all),
        "semia_fp": str(semia_fp_all),
        "semia_miss_rate": f"{semia_fn_all}/{gh_all}" if gh_all else "-",
    })

    return rows


def _pct(num: int, den: int) -> str:
    if den == 0:
        return "-"
    return f"{num / den * 100:.0f}%"


def print_report(
    skill_ids: list[str],
    detectors: list[str],
    human: dict[str, set[str]],
    vt: dict[str, set[str]],
    semia: dict[str, set[str]],
) -> None:
    # -- Section 1: Per-skill hit matrix (compact) --
    print()
    print("=" * 90)
    print("  Per-Skill Hit Matrix   (G=GitHub ground truth, V=VT, S=Semia)")
    print("  1=hit  .=not flagged  MISS=ground truth positive but not detected")
    print("=" * 90)

    for sid in skill_ids:
        h = human.get(sid, set())
        v = vt.get(sid, set())
        s = semia.get(sid, set())

        active_dets = [d for d in detectors if d in h or d in v or d in s]
        if not active_dets:
            print(f"\n  {sid}: (no labels from any source)")
            continue

        print(f"\n  {sid}:")
        print(f"    {'detector':<42}   G     V     S")
        print(f"    {'─'*42}  {'─'*4}  {'─'*4}  {'─'*4}")
        for det in active_dets:
            gh_hit, vt_hit, sm_hit = det in h, det in v, det in s
            g = "1" if gh_hit else "."
            vv = "MISS" if gh_hit and not vt_hit else ("1" if vt_hit else ".")
            ss = "MISS" if gh_hit and not sm_hit else ("1" if sm_hit else ".")
            print(f"    {det:<42}  {g:>4}  {vv:>4}  {ss:>4}")

    # -- Section 2: Label-level summary --
    # Count each (skill, label) pair as one hit
    gh_total = sum(len(v) for v in human.values())
    vt_total_hits = sum(len(v) for v in vt.values())
    sm_total_hits = sum(len(v) for v in semia.values())

    # TP/FN per detector
    print()
    print("=" * 90)
    print("  Label-Level Summary  (each skill x label = 1 hit; GitHub = ground truth)")
    print("=" * 90)
    print()
    hdr = (
        f"    {'detector':<42} {'G':>2}"
        f"  {'V_TP':>4} {'V_FN':>4} {'V_FP':>4} {'V_miss':>6}"
        f"  {'S_TP':>4} {'S_FN':>4} {'S_FP':>4} {'S_miss':>6}"
    )
    print(hdr)
    print(f"    {'─'*42} {'─'*2}  {'─'*4} {'─'*4} {'─'*4} {'─'*6}  {'─'*4} {'─'*4} {'─'*4} {'─'*6}")

    summary = compute_summary(skill_ids, detectors, human, vt, semia)
    for row in summary:
        det = row["detector"]
        gh_c = int(row["github_count"])
        vt_tp, vt_fn, vt_fp = int(row["vt_tp"]), int(row["vt_fn"]), int(row["vt_fp"])
        sm_tp, sm_fn, sm_fp = int(row["semia_tp"]), int(row["semia_fn"]), int(row["semia_fp"])

        v_miss = _pct(vt_fn, gh_c)
        s_miss = _pct(sm_fn, gh_c)

        if det == "ANY (skill-level)":
            print(f"    {'─'*42} {'─'*2}  {'─'*4} {'─'*4} {'─'*4} {'─'*6}  {'─'*4} {'─'*4} {'─'*4} {'─'*6}")
        print(
            f"    {det:<42} {gh_c:>2}"
            f"  {vt_tp:>4} {vt_fn:>4} {vt_fp:>4} {v_miss:>6}"
            f"  {sm_tp:>4} {sm_fn:>4} {sm_fp:>4} {s_miss:>6}"
        )

    # -- Section 3: Aggregate totals --
    # Flatten all (skill, label) pairs from ground truth
    gh_pairs = {(sid, lb) for sid, lbs in human.items() for lb in lbs}
    vt_pairs = {(sid, lb) for sid, lbs in vt.items() for lb in lbs}
    sm_pairs = {(sid, lb) for sid, lbs in semia.items() for lb in lbs}

    vt_tp_t = len(gh_pairs & vt_pairs)
    vt_fn_t = len(gh_pairs - vt_pairs)
    vt_fp_t = len(vt_pairs - gh_pairs)
    sm_tp_t = len(gh_pairs & sm_pairs)
    sm_fn_t = len(gh_pairs - sm_pairs)
    sm_fp_t = len(sm_pairs - gh_pairs)

    print()
    print("=" * 90)
    print("  Aggregate (all skill x label pairs)")
    print("=" * 90)
    print()
    print(f"    GitHub ground truth labels:  {len(gh_pairs)}")
    print(f"    VT flagged labels:           {len(vt_pairs)}")
    print(f"    Semia flagged labels:        {len(sm_pairs)}")
    print()
    print(f"    {'':>30} {'VT':>10}  {'Semia':>10}")
    print(f"    {'':>30} {'─'*10}  {'─'*10}")
    print(f"    {'True Positive (TP)':>30} {vt_tp_t:>6} {_pct(vt_tp_t, len(gh_pairs)):>4}  {sm_tp_t:>6} {_pct(sm_tp_t, len(gh_pairs)):>4}")
    print(f"    {'False Negative (FN/miss)':>30} {vt_fn_t:>6} {_pct(vt_fn_t, len(gh_pairs)):>4}  {sm_fn_t:>6} {_pct(sm_fn_t, len(gh_pairs)):>4}")
    print(f"    {'False Positive (FP)':>30} {vt_fp_t:>6} {_pct(vt_fp_t, len(vt_pairs) if vt_pairs else 1):>4}  {sm_fp_t:>6} {_pct(sm_fp_t, len(sm_pairs) if sm_pairs else 1):>4}")
    print(f"    {'Recall':>30} {_pct(vt_tp_t, len(gh_pairs)):>10}  {_pct(sm_tp_t, len(gh_pairs)):>10}")
    vt_prec_den = vt_tp_t + vt_fp_t
    sm_prec_den = sm_tp_t + sm_fp_t
    print(f"    {'Precision':>30} {_pct(vt_tp_t, vt_prec_den):>10}  {_pct(sm_tp_t, sm_prec_den):>10}")
    print(f"    {'Miss Rate (FN/GT)':>30} {_pct(vt_fn_t, len(gh_pairs)):>10}  {_pct(sm_fn_t, len(gh_pairs)):>10}")


def main() -> None:
    skill_ids = load_scope()
    detectors = load_canonical_labels()

    human = load_human_labels()
    vt = load_vt_labels()
    semia = load_semia_labels()

    # Filter to scope
    human = {k: v for k, v in human.items() if k in skill_ids}
    vt = {k: v for k, v in vt.items() if k in skill_ids}
    semia = {k: v for k, v in semia.items() if k in skill_ids}

    print(f"Scope: {len(skill_ids)} skills from {SCOPE_FILE.name}")
    print(f"GitHub labels: {sum(len(v) for v in human.values())} labels across {len(human)} skills")
    print(f"VT labels: {sum(len(v) for v in vt.values())} labels across {len(vt)} skills")
    print(f"Semia labels: {sum(len(v) for v in semia.values())} labels across {len(semia)} skills")

    # Write hit matrix CSV
    matrix = build_matrix(skill_ids, detectors, human, vt, semia)
    OUTPUT_MATRIX.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_MATRIX, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["skill_id", "detector", "github", "vt", "semia"])
        writer.writeheader()
        writer.writerows(matrix)
    print(f"\nHit matrix written to {OUTPUT_MATRIX}")

    # Write summary CSV
    summary = compute_summary(skill_ids, detectors, human, vt, semia)
    with open(OUTPUT_SUMMARY, "w", encoding="utf-8", newline="") as fh:
        cols = ["detector", "github_count", "vt_tp", "vt_fn", "vt_fp", "vt_miss_rate",
                "semia_tp", "semia_fn", "semia_fp", "semia_miss_rate"]
        writer = csv.DictWriter(fh, fieldnames=cols)
        writer.writeheader()
        writer.writerows(summary)
    print(f"Summary written to {OUTPUT_SUMMARY}")

    # Print report
    print_report(skill_ids, detectors, human, vt, semia)


if __name__ == "__main__":
    main()
