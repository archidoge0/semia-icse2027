#!/usr/bin/env python3
"""Compute inter-annotator agreement (IAA) on the labeled sample.

Reads resources/sample_data/vt_stratified_sample_labels_adjudicated.csv (columns
labels_A, labels_B and final_labels) and reports A/B agreement.

- raw_agreement_binary: % of skills where annotators A and B agree on
  the binary risky/clean call (treating a category other than NONE as risky)
- cohen_kappa_binary: Cohen's kappa on the same binary call
- mean_jaccard_per_skill: mean Jaccard similarity over the per-skill
  multi-label sets (excluding skills where both annotators left an
  empty set, which would otherwise give an undefined / 1.0-by-convention
  ratio that biases the mean upwards). Both behaviours are reported.

Usage:
    uv run python scripts/aggregate/agg_iaa.py
"""

from __future__ import annotations

import json
from pathlib import Path

from semia_audit.labels import ALL_LABELS
from semia_audit.benchmark import adjudicated, label_set

REPO_ROOT = Path(__file__).resolve().parents[2]
OUTPUT = REPO_ROOT / "output" / "iaa_stats.json"


def cohen_kappa(a: list[bool], b: list[bool]) -> float:
    n = len(a)
    if n == 0:
        return 0.0
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    p_a1 = sum(a) / n
    p_b1 = sum(b) / n
    pe = p_a1 * p_b1 + (1 - p_a1) * (1 - p_b1)
    return (po - pe) / (1 - pe) if pe != 1 else 1.0


def main() -> None:
    rows = list(adjudicated("vt_stratified_sample").values())

    a_bin = [bool(label_set(r.get("labels_A", ""))) for r in rows]
    b_bin = [bool(label_set(r.get("labels_B", ""))) for r in rows]

    n = len(rows)
    raw = sum(1 for x, y in zip(a_bin, b_bin) if x == y) / n if n else 0.0
    kappa = cohen_kappa(a_bin, b_bin)

    jaccs = []
    jaccs_excl_both_empty = []
    for r in rows:
        sa, sb = label_set(r.get("labels_A", "")), label_set(r.get("labels_B", ""))
        union = sa | sb
        if not union:
            jaccs.append(1.0)  # both empty -> perfect agreement by convention
            continue
        j = len(sa & sb) / len(union)
        jaccs.append(j)
        jaccs_excl_both_empty.append(j)

    pairs = n * len(ALL_LABELS)
    agreed_pairs = sum(len(ALL_LABELS) - len(sa ^ sb) for r in rows
                       for sa, sb in [(label_set(r["labels_A"]), label_set(r["labels_B"]))])

    stats = {
        "agreed_pairs": agreed_pairs,
        "category_pairs": pairs,
        "pair_agreement": round(agreed_pairs / pairs, 6) if pairs else None,
        "n_skills": n,
        "a_positive": sum(a_bin),
        "b_positive": sum(b_bin),
        "raw_agreement_binary": round(raw, 4),
        "cohen_kappa_binary": round(kappa, 4),
        "mean_jaccard_per_skill_incl_both_empty": round(sum(jaccs) / len(jaccs), 4) if jaccs else 0.0,
        "mean_jaccard_per_skill_excl_both_empty": round(
            sum(jaccs_excl_both_empty) / len(jaccs_excl_both_empty), 4
        )
        if jaccs_excl_both_empty
        else 0.0,
        "n_excluded_both_empty": len(jaccs) - len(jaccs_excl_both_empty),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(stats, indent=2) + "\n")

    print("Inter-annotator agreement:")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    print(f"\nWritten to {OUTPUT.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
