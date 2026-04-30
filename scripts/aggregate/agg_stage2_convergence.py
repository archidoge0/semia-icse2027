#!/usr/bin/env python3
"""Aggregate Stage 2 CGRS convergence statistics.

Reads every stage2_metadata.json under the chosen scope's output directory
and emits per-iteration score progression, iteration-count distribution,
stop-reason breakdown, and overall cost/variance summary.

Usage:
    uv run python scripts/aggregate/agg_stage2_convergence.py
    uv run python scripts/aggregate/agg_stage2_convergence.py --scope scope/dev_dataset.scope
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"


def _summarize(values: list[float]) -> dict[str, float]:
    if not values:
        return {"n": 0}
    n = len(values)
    s = sorted(values)
    return {
        "n": n,
        "mean": round(statistics.fmean(s), 4),
        "median": round(statistics.median(s), 4),
        "stdev": round(statistics.stdev(s), 4) if n > 1 else 0.0,
        "min": round(s[0], 4),
        "max": round(s[-1], 4),
    }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scope", type=Path, default=DEFAULT_SCOPE)
    p.add_argument("--output", type=Path,
                   default=REPO_ROOT / "output" / "stage2_convergence.json")
    p.add_argument("--csv-output", type=Path,
                   default=REPO_ROOT / "output" / "stage2_convergence.csv")
    args = p.parse_args()

    stages_dir = REPO_ROOT / "output" / "stages" / args.scope.stem
    paths = sorted(stages_dir.glob("*/stage2_metadata.json"))
    if not paths:
        raise SystemExit(f"No stage2_metadata.json under {stages_dir}.")

    records = []
    for meta_path in paths:
        meta = json.loads(meta_path.read_text())
        iters = meta.get("iterations", [])
        if not iters:
            continue
        accepted = [it for it in iters if it.get("accepted")]
        if not accepted:
            continue
        records.append({
            "skill": meta.get("skill_id", meta_path.parent.name),
            "n_configured": meta.get("n_iterations", 0),
            "n_accepted": len(accepted),
            "selected": meta.get("selected_iteration", 0),
            "first_valid": meta.get("first_attempt_valid", False),
            "score_iter0": accepted[0]["score"],
            "score_final": accepted[-1]["score"],
            "delta": accepted[-1]["score"] - accepted[0]["score"],
            "stop_reason": meta.get("stop_reason", ""),
            "total_attempts": sum(it.get("attempts", 1) for it in iters),
            "scores": [it["score"] for it in accepted],
        })

    n = len(records)

    # --- Per-iteration score progression ---
    max_iter = max(r["n_accepted"] for r in records)
    per_iter = []
    for i in range(max_iter):
        scores_at_i = [r["scores"][i] for r in records if len(r["scores"]) > i]
        row = _summarize(scores_at_i)
        row["iteration"] = i
        if i == 0:
            row["marginal_delta"] = 0.0
        else:
            prev = [r["scores"][i - 1] for r in records if len(r["scores"]) > i]
            row["marginal_delta"] = round(statistics.fmean(scores_at_i) - statistics.fmean(prev), 4)
        per_iter.append(row)

    # --- Overall summary ---
    n_accepted = [r["n_accepted"] for r in records]
    total_attempts = [r["total_attempts"] for r in records]
    s0 = [r["score_iter0"] for r in records]
    sf = [r["score_final"] for r in records]
    deltas = [r["delta"] for r in records]
    first_valid_count = sum(1 for r in records if r["first_valid"])
    improved_count = sum(1 for d in deltas if d > 0)
    stop_reasons = dict(Counter(r["stop_reason"] for r in records).most_common())

    summary = {
        "n_skills": n,
        "budget_N": records[0]["n_configured"] if records else 0,
        "accepted_iterations": _summarize(n_accepted),
        "total_llm_calls": _summarize(total_attempts),
        "total_llm_calls_sum": sum(total_attempts),
        "score_iter0": _summarize(s0),
        "score_final": _summarize(sf),
        "score_delta": _summarize(deltas),
        "skills_improved": improved_count,
        "skills_improved_pct": round(improved_count / n * 100, 1),
        "first_attempt_valid": first_valid_count,
        "first_attempt_valid_pct": round(first_valid_count / n * 100, 1),
        "stop_reasons": stop_reasons,
        "iteration_distribution": dict(Counter(n_accepted)),
    }

    report = {
        "scope": str(args.scope.relative_to(REPO_ROOT)),
        "summary": summary,
        "per_iteration": per_iter,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")

    # --- CSV per-iteration table ---
    with open(args.csv_output, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["iteration", "n_skills", "mean_score", "stdev", "marginal_delta"])
        for row in per_iter:
            w.writerow([row["iteration"], row["n"], row["mean"], row["stdev"], row["marginal_delta"]])
        w.writerow(["final", n,
                     round(statistics.fmean(sf), 4),
                     round(statistics.stdev(sf), 4),
                     round(statistics.fmean(deltas), 4)])

    # --- Print ---
    print(f"CGRS convergence over {n} skills (budget N={summary['budget_N']}):\n")

    print("Per-iteration score progression:")
    print(f"  {'Iter':<6} {'n':>5} {'Score (mean±σ)':>18} {'Δ':>8}")
    for row in per_iter:
        print(f"  {row['iteration']:<6} {row['n']:>5} "
              f"{row['mean']:.4f} ± {row['stdev']:.4f}  "
              f"{'+' if row['marginal_delta'] >= 0 else ''}{row['marginal_delta']:.4f}")
    print(f"  {'final':<6} {n:>5} "
          f"{summary['score_final']['mean']:.4f} ± {summary['score_final']['stdev']:.4f}  "
          f"+{summary['score_delta']['mean']:.4f} (cumul.)")

    print(f"\nLLM calls/skill: {summary['total_llm_calls']['mean']:.2f} mean, "
          f"{sum(total_attempts)} total")
    print(f"First-attempt valid: {first_valid_count}/{n} ({summary['first_attempt_valid_pct']}%)")
    print(f"Skills improved: {improved_count}/{n} ({summary['skills_improved_pct']}%)")
    print(f"Stdev reduction: {summary['score_iter0']['stdev']:.3f} → "
          f"{summary['score_final']['stdev']:.3f} "
          f"({(1 - summary['score_final']['stdev']/summary['score_iter0']['stdev'])*100:.0f}%)")
    print(f"Stop reasons: {stop_reasons}")
    print(f"\nWritten to {args.output.relative_to(REPO_ROOT)}")
    print(f"CSV table: {args.csv_output.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
