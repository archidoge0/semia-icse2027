"""Recompute the five-baseline comparison using saved decisions only."""
import argparse
import csv
import hashlib
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent
SS_SHA = "2063f637ce8329b18c97ecfcd24672090b455f026b1c8eb594aa5645d6b23bdb"


def table(path):
    with path.open() as f:
        records = list(csv.DictReader(f))
    items = {r["skill_id"]: r for r in records}
    if len(items) != 541 or len(records) != 541:
        raise ValueError(f"Expected 541 unique IDs in {path}")
    return items


def compare():
    static = HERE / "static.csv"
    if hashlib.sha256(static.read_bytes()).hexdigest() != SS_SHA:
        raise ValueError("Static results have changed")
    scans = table(static)
    matrix = table(HERE.parent / "supplement13/predictions.csv")
    if matrix.keys() != scans.keys():
        raise ValueError("Sample mismatch")
    for key, r in scans.items():
        score = int(r["score"])
        level = "DO_NOT_INSTALL" if score > 50 else "CAUTION" if score > 20 else "SAFE"
        if level != r["recommendation"] or not 0 <= score <= 100:
            raise ValueError(f"Invalid recommendation for {key}")
        matrix[key]["ss_static"] = "0" if level == "SAFE" else "1"
    fields = ("final", "opus46", "ss_static", "clawscan", "vt",
              "skillscan", "skillsieve_l1", "skillsieve_final")
    if any(r[k] not in ("0", "1") for r in matrix.values() for k in fields):
        raise ValueError("Incomplete decisions")
    gold = {i for i, r in matrix.items() if r["final"] == "1"}
    if len(gold) != 233:
        raise ValueError("Unexpected reviewed label count")
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow("method,n,tp,fp,fn,tn,precision_pct,recall_pct,f1_pct".split(","))
    for method in fields[1:]:
        flags = {i for i, r in matrix.items() if r[method] == "1"}
        tp = len(flags & gold)
        w.writerow([method, len(matrix), tp, len(flags - gold), len(gold - flags),
                    len(matrix) - len(gold | flags), f"{100*tp/len(flags):.4f}",
                    f"{100*tp/len(gold):.4f}", f"{200*tp/(len(flags)+len(gold)):.4f}"])
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    result = compare()
    target = HERE / "metrics.csv"
    if parser.parse_args().write:
        target.write_text(result)
    elif result != target.read_text():
        raise SystemExit("Saved results differ")
    print(result, end="")
