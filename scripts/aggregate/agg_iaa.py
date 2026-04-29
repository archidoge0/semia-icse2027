#!/usr/bin/env python3
"""Compute inter-annotator agreement (IAA) on the labeled sample.

Reads resources/sample_data/vt_stratified_sample_resolved.csv (columns
a_labels, b_labels) and emits:

- raw_agreement_binary: % of skills where annotators A and B agree on
  the binary risky/clean call (treating non-empty != N.A. as risky)
- cohen_kappa_binary: Cohen's kappa on the same binary call
- mean_jaccard_per_skill: mean Jaccard similarity over the per-skill
  multi-label sets (excluding skills where both annotators left an
  empty set, which would otherwise give an undefined / 1.0-by-convention
  ratio that biases the mean upwards). Both behaviours are reported.

Usage:
    uv run python scripts/aggregate/agg_iaa.py
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RESOLVED_CSV = REPO_ROOT / "resources" / "sample_data" / "vt_stratified_sample_resolved.csv"
OUTPUT = REPO_ROOT / "output" / "iaa_stats.json"


def split(s: str) -> set[str]:
    return {t for t in (s or "").split(";") if t and t.strip().upper() != "N.A."}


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
    with RESOLVED_CSV.open(newline="") as f:
        rows = list(csv.DictReader(f))

    a_bin = [bool(split(r.get("a_labels", ""))) for r in rows]
    b_bin = [bool(split(r.get("b_labels", ""))) for r in rows]

    n = len(rows)
    raw = sum(1 for x, y in zip(a_bin, b_bin) if x == y) / n if n else 0.0
    kappa = cohen_kappa(a_bin, b_bin)

    jaccs = []
    jaccs_excl_both_empty = []
    for r in rows:
        sa, sb = split(r.get("a_labels", "")), split(r.get("b_labels", ""))
        union = sa | sb
        if not union:
            jaccs.append(1.0)  # both empty -> perfect agreement by convention
            continue
        j = len(sa & sb) / len(union)
        jaccs.append(j)
        jaccs_excl_both_empty.append(j)

    stats = {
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
