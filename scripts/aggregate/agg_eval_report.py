#!/usr/bin/env python3
"""Single-shot: regenerate every number that backs sections/eval.tex,
then diff actual vs. paper-claimed.

Inputs (must already exist; this script reads, does not regenerate them):
- output/corpus_stats.json                       (make agg-corpus-stats)
- output/iaa_stats.json                          (make agg-iaa)
- output/vt_stratified_sample_comparison_summary.csv      (make agg-vt-stratified-comparison)
- output/per_category_recall.csv                 (make agg-per-category-recall)
- output/zeroday/semantic_vulnerable_skills.txt  (make list-zeroday-skills)
- output/vt_stratified_sample_ablation_full_comparison_summary.csv (make ablation-full-comparison)

Output: output/eval_report.md
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "output"
REPORT = OUT_DIR / "eval_report.md"

# Paper-claimed numbers, copied verbatim from sections/eval.tex.
PAPER = {
    "total_skills": 13728,
    "vt_dataset": 10853,
    "sample_size": 541,
    "gt_positive": 301,
    "gt_clean": 240,
    "gt_positive_rate": 0.556,
    "clawhub_uncovered": 17,
    "clawhub_covered": 524,
    "clawhub_gt_pos": 291,
    "clawhub_gt_clean": 233,
    "raw_agreement": 0.915,
    "kappa": 0.83,
    "jaccard": 0.87,
    "zeroday": 133,
    # RQ1/RQ2 effectiveness (P, R, F1, FPR, FNR, TP, FP, FN, TN)
    "rq1": {
        "vt":      (0.891, 0.136, 0.236, 0.021, 0.864, 41,  5,   260, 235),
        "clawhub": (0.732, 0.526, 0.612, 0.240, 0.474, 153, 56,  138, 177),
        "semia":   (0.845, 0.977, 0.906, 0.225, 0.023, 294, 54,  7,   186),
    },
    # RQ4 ablation: alias -> metrics
    "rq4": {
        "semia":     (0.845, 0.977, 0.906, 0.225, 0.023, 294, 54,  7,  186),
        "iteration": (0.841, 0.894, 0.866, 0.213, 0.106, 269, 51,  32, 189),  # w/o refinement
        "deepseekv4":(0.764, 0.827, 0.794, 0.321, 0.173, 249, 77,  52, 163),
        "sonnet":    (0.760, 0.894, 0.821, 0.354, 0.106, 269, 85,  32, 155),
        "gpt53":     (0.724, 0.861, 0.786, 0.413, 0.140, 259, 99,  42, 141),
        "gpt54":     (0.722, 0.907, 0.804, 0.438, 0.093, 273, 105, 28, 135),
        "pipeline":  (0.685, 0.731, 0.707, 0.421, 0.269, 220, 101, 81, 139),  # w/o SDL
    },
    # Per-category: code -> (#GT, #Det, recall)
    "rq2": {
        "MHG":  (278, 270, 0.971),
        "HPSC": (6,   6,   1.000),
        "SLRO": (37,  35,  0.946),
        "DEP":  (10,  10,  1.000),
        "UMA":  (14,  14,  1.000),
        "UCI":  (97,  93,  0.959),
        "IEC":  (23,  22,  0.957),
        "BCC":  (5,   5,   1.000),
        "OBF":  (2,   2,   1.000),
        "HCC":  (1,   1,   1.000),
        "DMP":  (4,   4,   1.000),
        "Total":(477, 462, 0.969),
    },
}


def diff(actual, claimed, tol_pct=0.5, tol_abs=1):
    """Return a marker string: ✅ ok, ⚠️ near, ❌ off."""
    if isinstance(actual, float) and isinstance(claimed, float):
        if abs(actual - claimed) * 100 <= tol_pct:
            return "✅"
        if abs(actual - claimed) * 100 <= tol_pct * 4:
            return "⚠️"
        return "❌"
    if isinstance(actual, int) and isinstance(claimed, int):
        if abs(actual - claimed) <= tol_abs:
            return "✅"
        if abs(actual - claimed) <= tol_abs * 5:
            return "⚠️"
        return "❌"
    return "❓"


def fmt_num(v, kind):
    if v is None:
        return "—"
    if kind == "pct":
        return f"{v*100:.1f}%"
    return str(v)


def load_corpus():
    with (OUT_DIR / "corpus_stats.json").open() as f:
        return json.load(f)


def load_iaa():
    with (OUT_DIR / "iaa_stats.json").open() as f:
        return json.load(f)


def load_summary_csv(path: Path):
    with path.open(newline="") as f:
        return {r.get("system", ""): r for r in csv.DictReader(f)}


def metrics_tuple(row):
    return (
        float(row["precision"]),
        float(row["recall"]),
        float(row["f1"]),
        float(row["fpr"]),
        float(row["fnr"]),
        int(row["tp"]),
        int(row["fp"]),
        int(row["fn"]),
        int(row["tn"]),
    )


def fmt_metrics_row(label, actual, claimed):
    cells = []
    fields = [("P", "pct"), ("R", "pct"), ("F1", "pct"),
              ("FPR", "pct"), ("FNR", "pct"),
              ("TP", "int"), ("FP", "int"), ("FN", "int"), ("TN", "int")]
    for i, (name, kind) in enumerate(fields):
        a, c = actual[i], claimed[i]
        ok = diff(a, c) if (a is not None and c is not None) else "❓"
        cells.append(f"{fmt_num(a, kind)} / {fmt_num(c, kind)} {ok}")
    return f"| {label} | " + " | ".join(cells) + " |"


def load_zeroday_count():
    p = OUT_DIR / "zeroday" / "semantic_vulnerable_skills.txt"
    if not p.exists():
        return None
    return sum(1 for line in p.read_text().splitlines() if line.strip())


def load_per_category():
    p = OUT_DIR / "per_category_recall.csv"
    if not p.exists():
        return {}
    out = {}
    with p.open(newline="") as f:
        for r in csv.DictReader(f):
            out[r["category"]] = (int(r["gt_instances"]), int(r["detected"]),
                                  float(r["recall"]) if r["recall"] else 0.0)
    return out


def main() -> None:
    lines = []
    lines.append("# Eval-section number reconciliation\n")
    lines.append("Format: **actual / paper-claimed** (✅ match, ⚠️ near, ❌ off).\n")

    # --- Corpus stats ---
    c = load_corpus()
    lines.append("## §3.1 Dataset stats\n")
    lines.append("| Item | Actual / Paper |")
    lines.append("|---|---|")
    rows = [
        ("Total skills collected", c["total_skills_collected"], PAPER["total_skills"], "int"),
        ("vt_dataset (VT-scanned)", c["vt_dataset_size"], PAPER["vt_dataset"], "int"),
        ("Stratified sample", c["stratified_sample_size"], PAPER["sample_size"], "int"),
        ("GT positive skills", c["gt_positive_skills"], PAPER["gt_positive"], "int"),
        ("GT clean skills", c["gt_clean_skills"], PAPER["gt_clean"], "int"),
        ("Positive rate", c["gt_positive_rate"], PAPER["gt_positive_rate"], "pct"),
        ("ClawHub covered", c["clawhub_covered_skills"], PAPER["clawhub_covered"], "int"),
        ("ClawHub uncovered", c["clawhub_uncovered_skills"], PAPER["clawhub_uncovered"], "int"),
        ("ClawHub GT positive (covered)", c["clawhub_gt_positive"], PAPER["clawhub_gt_pos"], "int"),
        ("ClawHub GT clean (covered)", c["clawhub_gt_clean"], PAPER["clawhub_gt_clean"], "int"),
    ]
    for name, a, p, kind in rows:
        lines.append(f"| {name} | {fmt_num(a, kind)} / {fmt_num(p, kind)} {diff(a, p)} |")
    lines.append("")

    # --- IAA ---
    i = load_iaa()
    lines.append("## §3.1 Inter-annotator agreement\n")
    lines.append("| Metric | Actual / Paper |")
    lines.append("|---|---|")
    iaa_rows = [
        ("Raw binary agreement", i["raw_agreement_binary"], PAPER["raw_agreement"], "pct"),
        ("Cohen's κ (binary)", i["cohen_kappa_binary"], PAPER["kappa"], "int"),  # κ is decimal but treat as float
        ("Mean per-skill Jaccard (incl. both-empty)",
         i["mean_jaccard_per_skill_incl_both_empty"], PAPER["jaccard"], "int"),
        ("Mean per-skill Jaccard (excl. both-empty)",
         i["mean_jaccard_per_skill_excl_both_empty"], PAPER["jaccard"], "int"),
    ]
    for name, a, p, _ in iaa_rows:
        marker = "✅" if abs(a - p) <= 0.02 else "⚠️" if abs(a - p) <= 0.05 else "❌"
        lines.append(f"| {name} | {a:.3f} / {p:.3f} {marker} |")
    lines.append("")

    # --- RQ1/RQ2 effectiveness table ---
    rq1 = load_summary_csv(OUT_DIR / "vt_stratified_sample_comparison_summary.csv")
    lines.append("## §3.2 RQ1/RQ2 Effectiveness (skill-level)\n")
    header = "| System | P | R | F1 | FPR | FNR | TP | FP | FN | TN |"
    sep = "|---|" + "---|" * 9
    lines.append(header)
    lines.append(sep)
    for sys_name in ("vt", "clawhub", "semia"):
        if sys_name not in rq1:
            continue
        actual = metrics_tuple(rq1[sys_name])
        claimed = PAPER["rq1"][sys_name]
        lines.append(fmt_metrics_row(sys_name, actual, claimed))
    lines.append("")

    # --- Per-category recall ---
    pc = load_per_category()
    lines.append("## §3.2 Per-category recall (GT=final_labels)\n")
    lines.append("| Category | #GT | #Det | Recall |")
    lines.append("|---|---|---|---|")
    for code in ["MHG","HPSC","SLRO","DEP","UMA","UCI","IEC","BCC","OBF","HCC","DMP","Total"]:
        if code not in pc:
            continue
        gt, det, r = pc[code]
        pgt, pdet, prec = PAPER["rq2"][code]
        gt_ok = diff(gt, pgt)
        det_ok = diff(det, pdet)
        rcl_str = f"{r*100:.1f}%" if gt else "N/A"
        prec_str = f"{prec*100:.1f}%"
        rcl_ok = "✅" if abs(r - prec) <= 0.005 else "⚠️" if abs(r - prec) <= 0.02 else "❌"
        lines.append(f"| {code} | {gt} / {pgt} {gt_ok} | {det} / {pdet} {det_ok} | {rcl_str} / {prec_str} {rcl_ok} |")
    lines.append("")

    # --- RQ3 zero-day ---
    zd = load_zeroday_count()
    lines.append("## §3.3 RQ3 Zero-day discoveries\n")
    if zd is None:
        lines.append("| Zero-day count | — / 49 ❓ (run `make list-zeroday-skills` first) |")
    else:
        marker = diff(zd, PAPER["zeroday"], tol_abs=2)
        lines.append(f"| Zero-day count (vt=0 ∧ github=0 ∧ semia=1 ∧ final confirmed) | {zd} / {PAPER['zeroday']} {marker} |")
    lines.append("")

    # --- RQ4 ablation ---
    rq4 = load_summary_csv(OUT_DIR / "vt_stratified_sample_ablation_full_comparison_summary.csv")
    lines.append("## §3.4 RQ4 Ablation (skill-level)\n")
    lines.append(header)
    lines.append(sep)
    order = ["semia", "iteration", "deepseekv4", "sonnet", "gpt53", "gpt54", "pipeline"]
    for sys_name in order:
        if sys_name not in rq4:
            continue
        actual = metrics_tuple(rq4[sys_name])
        claimed = PAPER["rq4"][sys_name]
        lines.append(fmt_metrics_row(sys_name, actual, claimed))
    lines.append("")

    REPORT.write_text("\n".join(lines) + "\n")
    print(f"Report written: {REPORT.relative_to(REPO_ROOT)}")
    print()
    print("\n".join(lines))


if __name__ == "__main__":
    main()
