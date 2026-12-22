"""Recompute skill-level and micro metrics from archived selection.csv, without an API."""
import argparse
import csv
import sys
from pathlib import Path

CATEGORIES = "MHG UCI DEP IEC SLRO UDS HCC SC OBF DMP BCC".split()


def categories(cell):
    if cell == "NONE":
        return set()
    values = cell.split(";")
    if len(set(values)) != len(values) or not set(values).issubset(CATEGORIES):
        raise ValueError(f"Invalid label set: {cell}")
    return set(values)


def metrics(rows):
    if not rows or len({row["skill_id"] for row in rows}) != len(rows):
        raise ValueError("Expected one row per skill")
    pairs = [(categories(x["prediction"]), categories(x["gold"])) for x in rows]
    for cat in ["overall", "micro", *CATEGORIES]:
        def select(labels):
            if cat == "overall":
                return {"any"} if labels else set()
            if cat == "micro":
                return labels
            return labels & {cat}

        tp = fp = fn = 0
        for prediction, gold in pairs:
            p, g = select(prediction), select(gold)
            tp += len(p & g)
            fp += len(p - g)
            fn += len(g - p)

        def pct(a, b):
            return round(100 * a / b, 4) if b else None

        yield dict(category=cat, skills=len(rows), positive=tp+fn, TP=tp, FP=fp, FN=fn,
                   P=pct(tp, tp+fp), R=pct(tp, tp+fn), F1=pct(2*tp, 2*tp+fp+fn))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    with (args.archive / "selection.csv").open(encoding="utf-8", newline="") as stream:
        results = list(metrics(list(csv.DictReader(stream))))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
