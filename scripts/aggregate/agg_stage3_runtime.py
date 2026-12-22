#!/usr/bin/env python3
"""Aggregate per-skill Stage 3 runtimes into summary statistics.

Reads every stage3_metadata.json under the chosen scope's output directory
and emits mean / median / p95 / max / sum across each timed phase
(souffle, parse, write, total). The hardware string defaults to the
benchmark workstation in the paper (Apple M3 Max, 36 GB).

Usage:
    uv run python scripts/aggregate/agg_stage3_runtime.py
    uv run python scripts/aggregate/agg_stage3_runtime.py --scope scope/dev_dataset.scope
"""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCOPE = REPO_ROOT / "scope" / "vt_stratified_sample.scope"
DEFAULT_HW = "Apple M3 Max, 36 GB unified, macOS 15.2"


def _summarize(values: list[float]) -> dict[str, float]:
    if not values:
        return {"n": 0}
    s = sorted(values)
    n = len(s)
    return {
        "n": n,
        "sum": round(sum(s), 4),
        "mean": round(statistics.fmean(s), 4),
        "median": round(statistics.median(s), 4),
        "p95": round(s[max(0, int(0.95 * n) - 1)], 4),
        "max": round(s[-1], 4),
        "min": round(s[0], 4),
        "stdev": round(statistics.stdev(s), 4) if n > 1 else 0.0,
    }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scope", type=Path, default=DEFAULT_SCOPE)
    p.add_argument("--output", type=Path,
                   default=REPO_ROOT / "output" / "stage3_runtime.json")
    p.add_argument("--hardware", default=DEFAULT_HW)
    args = p.parse_args()

    stages_dir = REPO_ROOT / "output" / "stages" / args.scope.stem
    skill_dirs = {
        line.strip().replace("/", "__")
        for line in args.scope.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    paths = sorted(
        path for path in stages_dir.glob("*/stage3_metadata.json")
        if path.parent.name in skill_dirs
    )
    if not paths:
        raise SystemExit(f"No stage3_metadata.json under {stages_dir}. "
                         f"Run `make audit-stage3 SCOPE={args.scope}` first.")

    metas = [json.loads(p.read_text()) for p in paths]

    phases = ("souffle_seconds", "parse_seconds", "write_seconds", "total_seconds")
    summary = {phase: _summarize([m[phase] for m in metas]) for phase in phases}

    report = {
        "scope": str(args.scope.relative_to(REPO_ROOT)),
        "n_skills": len(metas),
        "hardware": args.hardware,
        "phases": summary,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")

    print(f"Stage 3 runtime over {len(metas)} skills ({args.hardware}):")
    print(f"  {'phase':<10} {'mean':>8} {'median':>8} {'p95':>8} {'max':>8} {'sum':>10}")
    for phase, s in summary.items():
        name = phase.replace("_seconds", "")
        print(f"  {name:<10} {s['mean']:>7.3f}s {s['median']:>7.3f}s "
              f"{s['p95']:>7.3f}s {s['max']:>7.3f}s {s['sum']:>9.2f}s")
    print(f"\nWritten to {args.output.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
