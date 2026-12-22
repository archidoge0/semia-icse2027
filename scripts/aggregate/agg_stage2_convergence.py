#!/usr/bin/env python3
"""Aggregate Stage 2 CGRS convergence statistics.

Reads every stage2_metadata.json under the chosen scope's output directory
and emits per-iteration score progression, iteration-count distribution,
stop-reason breakdown, and overall cost/variance summary.

Usage:
    uv run python scripts/aggregate/agg_stage2_convergence.py
    uv run python scripts/aggregate/agg_stage2_convergence.py --scope scope/dev_146.scope
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import Counter, defaultdict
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


def aggregate(metadata: list[dict]) -> dict:
    """Group by actual iteration index, keeping rejected and invalid attempts."""
    by_iteration = defaultdict(list)
    traces = []
    first_scores, final_scores, gains = [], [], []
    first_valid = 0
    for meta in metadata:
        best = None
        log = []
        for step in meta["iterations"]:
            idx = step["iteration"]
            if idx != len(log):
                raise ValueError(f"Nonconsecutive iteration {idx} for {meta['skill_id']}")
            valid = step["valid"]
            candidate = step["score"] if valid else None
            previous = best
            state = "invalid"
            if valid:
                if step["accepted"]:
                    best = candidate
                    state = "accepted"
                else:
                    state = "rollback"
            entry = dict(iteration=idx, state=state, attempts=step["attempts"],
                         candidate=candidate, best=best,
                         gain=None if previous is None else best - previous)
            log.append(entry)
            by_iteration[idx].append(entry)
        initial = log[0]["candidate"] if log else None
        first_valid += int(initial is not None and log[0]["attempts"] == 1)
        if initial is not None:
            first_scores.append(initial)
        final = None
        selected = meta.get("selected_iteration")
        if meta.get("completed") and selected is not None:
            if not 0 <= selected < len(log) or log[selected]["state"] != "accepted":
                raise ValueError(f"Invalid selected iteration for {meta['skill_id']}")
            final = log[selected]["candidate"]
            final_scores.append(final)
            if initial is not None:
                gains.append(final - initial)
        traces.append(dict(skill_id=meta["skill_id"], iterations=log, selected=selected,
                           final=final, stop_reason=meta.get("stop_reason") or "incomplete",
                           attempts=sum(x["attempts"] for x in log)))

    per_iteration = []
    for idx, steps in sorted(by_iteration.items()):
        states = Counter(x["state"] for x in steps)
        def values(field):
            return _summarize([x[field] for x in steps if x[field] is not None])
        per_iteration.append(dict(iteration=idx, n=len(steps), accepted=states["accepted"],
                                  rollback=states["rollback"], invalid=states["invalid"],
                                  attempts=sum(x["attempts"] for x in steps),
                                  candidate=values("candidate"), best=values("best"),
                                  gain=values("gain")))
    n = len(traces)
    attempts = [r["attempts"] for r in traces]
    counts = [len(r["iterations"]) for r in traces]
    summary = dict(
        n_skills=n, n_completed=len(final_scores),
        iteration_distribution=dict(Counter(counts)), actual_iterations=_summarize(counts),
        accepted_iterations=_summarize([sum(x["state"] == "accepted" for x in r["iterations"])
                                        for r in traces]),
        total_llm_calls=_summarize(attempts), total_llm_calls_sum=sum(attempts),
        score_iter0=_summarize(first_scores), score_final=_summarize(final_scores),
        score_delta=_summarize(gains), skills_improved=sum(g > 0 for g in gains),
        first_attempt_valid=first_valid, stop_reasons=dict(Counter(r["stop_reason"] for r in traces)),
    )
    return dict(summary=summary, per_iteration=per_iteration, traces=traces)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scope", type=Path, default=DEFAULT_SCOPE)
    p.add_argument("--output", type=Path)
    p.add_argument("--csv-output", type=Path)
    args = p.parse_args()
    name = args.scope.stem
    prefix = "" if name == DEFAULT_SCOPE.stem else name + "_"
    output = args.output or REPO_ROOT / "output" / f"{prefix}stage2_convergence.json"
    csv_output = args.csv_output or REPO_ROOT / "output" / f"{prefix}stage2_convergence.csv"
    root = REPO_ROOT / "output/stages" / name
    ids = [s.strip() for s in args.scope.read_text().splitlines()
           if s.strip() and not s.lstrip().startswith("#")]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate skill in scope")
    metadata, missing = [], []
    for sid in ids:
        path = root / sid.replace("/", "__") / "stage2_metadata.json"
        if not path.exists():
            missing.append(sid)
            continue
        meta = json.loads(path.read_text())
        if meta["skill_id"] != sid:
            raise ValueError(f"Wrong skill in {path}")
        metadata.append(meta)
    if not metadata:
        raise SystemExit(f"No stage2_metadata.json under {root}.")
    report = aggregate(metadata)
    report.update(scope=str(args.scope), scope_size=len(ids), missing_metadata=missing)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    csv_output.parent.mkdir(parents=True, exist_ok=True)
    with csv_output.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["iteration", "n_skills", "accepted", "rollback", "invalid", "attempts",
                         "candidate_n", "candidate_mean", "best_n", "best_mean", "gain_n", "mean_gain"])
        for r in report["per_iteration"]:
            writer.writerow([r[k] for k in ("iteration", "n", "accepted", "rollback", "invalid", "attempts")]
                            + [v for k in ("candidate", "best", "gain") for v in (r[k]["n"], r[k].get("mean"))])
    print(f"{len(metadata)}/{len(ids)} skills with metadata, {len(missing)} missing")
    print(json.dumps(report["summary"], indent=2))


if __name__ == "__main__":
    main()
